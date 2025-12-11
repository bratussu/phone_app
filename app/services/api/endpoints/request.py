from fastapi import APIRouter
from fastapi.responses import ORJSONResponse
from starlette.status import HTTP_201_CREATED, HTTP_409_CONFLICT, HTTP_200_OK, HTTP_404_NOT_FOUND, HTTP_204_NO_CONTENT
from pydantic_extra_types.phone_numbers import PhoneNumber

from repository.redis import Entity
from schema.entity import CreateEntity

# Без префикса
router = APIRouter()

@router.get(
    "",
    summary='Get address by phone',
    description='Метод, который получает адрес по телефону.',
)
def get_address(phone_number: PhoneNumber):
    res = Entity.get_address(phone=phone_number)
    if res:
        return ORJSONResponse(res.dict(), status_code=HTTP_200_OK, media_type='application/json')
    else:
        return ORJSONResponse('', status_code=HTTP_404_NOT_FOUND)

@router.post(
    "",
    summary='Post address by phone',
    description='Метод, который создает адрес по телефону.',
)
def post_address(entity: CreateEntity):
    res = Entity.put_address(phone=entity.phone_number, address=entity.address)
    if res:
        return ORJSONResponse('', status_code=HTTP_201_CREATED)
    else:
        return ORJSONResponse('', status_code=HTTP_409_CONFLICT)

@router.patch(
    "",
    summary='Patch address by phone',
    description='Метод, который корректирует адрес по телефону.',
)
def patch_address(entity: CreateEntity):
    res = Entity.patch_address(entity.phone_number, entity.address)
    if res:
        return ORJSONResponse('', status_code=HTTP_200_OK)
    else:
        return ORJSONResponse('', status_code=HTTP_404_NOT_FOUND)

@router.delete(
    "",
    summary='delete address by phone',
    description='Метод, который удаляет адрес по телефону.',
)
def delete_address(phone_number: PhoneNumber):
    res = Entity.delete_address(phone_number)
    if res:
        return ORJSONResponse('', status_code=HTTP_204_NO_CONTENT)
    else:
        return ORJSONResponse('', status_code=HTTP_404_NOT_FOUND)
