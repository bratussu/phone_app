import redis
import pickle

import settings
from schema.entity import Address

redis_client = redis.StrictRedis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=settings.REDIS_DB)


class RedisRepo:
    def __init__(self):
        self.redis = redis.StrictRedis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=settings.REDIS_DB)

    def __enter__(self):
        return self.redis

    def __exit__(self, type, value, traceback):
        self.redis.close()
        # raise RedisException


class Entity:

    @staticmethod
    def get_address(phone: str) -> Address:
        with redis_client as r:
            address_raw = r.get(phone)
            return pickle.loads(address_raw) if address_raw else None

    @staticmethod
    def put_address(phone: str, address: Address) -> bool:
        print(phone)
        with redis_client as r:
            res = r.set(phone, pickle.dumps(address), nx=True)
            # res может быть True или None. Принципиально добавление bool() не повлияет на код,
            # но ответ всегда будет иметь тип bool
            return bool(res)

    @staticmethod
    def patch_address(phone: str, address: Address) -> bool:
        with redis_client as r:
            res = r.set(phone, pickle.dumps(address), xx=True)
            return bool(res)

    @staticmethod
    def delete_address(phone: str) -> bool:
        with redis_client as r:
            res = r.delete(phone)
            return bool(res)
