from pydantic import BaseModel, model_validator
from api.config import ADDRESS_CACHE

class PhoneSchema(BaseModel):
    phone: str
    _cache_name: str = ''

    @model_validator(mode='after')
    def set_cache_name(self):
        self._cache_name = ADDRESS_CACHE.format(phone=self.phone)
        return self


class PhoneAddressSchema(PhoneSchema):
    address: str


class ResponseSchema(BaseModel):
    client_phone: str
    client_address: str