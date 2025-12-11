from pydantic import Field, model_validator
from pydantic_extra_types.phone_numbers import PhoneNumber

from schema.base import PydanticModel


class Address(PydanticModel):
    postcode: str = Field(description="Почтовый код", examples=['202020'])
    region: str = Field(description="Регион", examples=['Дальний'])
    city: str = Field(description="Город", examples=['Тьмутаракань'])
    street: str = Field(description="Улица", examples=['Ленина'])
    house: str | None = Field(description="Дом №", examples=['1'])
    building: str | None = Field(description="Здание №", examples=['1'])

class CreateEntity(PydanticModel):
    """ Входная схема создания сущности """
    phone_number: PhoneNumber = Field(description="Номер телефона", examples=['+71234567890'])
    # Можно использовать готовый тип PhoneNumber вместо кастомного, но он не поддерживает запись телефонов с 8
    address: Address = Field(description="Адресс")

