import orjson
from pydantic import BaseModel


def orjson_dumps(v, *, default):
    return orjson.dumps(v, default=default).decode()


class PydanticModel(BaseModel):
    """ Модель для использования orjson """
    class Config:
        json_loads = orjson.loads
        json_dumps = orjson_dumps
        from_attributes = True