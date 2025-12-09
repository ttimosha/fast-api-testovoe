from fastapi import APIRouter, Depends, status, Response
from api.dependencies import RedisClient, verify_query_cache_name, verify_body_cache_name
from typing import Annotated
from api.schemas import PhoneSchema, ResponseSchema, PhoneAddressSchema
from datetime import timedelta

router = APIRouter(prefix='/cache/address')


@router.get('', responses={status.HTTP_404_NOT_FOUND: {"detail": "Not Found"}})
async def get_address(
    phone: Annotated[PhoneSchema, Depends(verify_query_cache_name)], 
    redis_client: RedisClient
) -> ResponseSchema:
    address = await redis_client.get(name=phone._cache_name)
    return ResponseSchema(client_phone=phone.phone, client_address=address)


@router.post('', status_code=status.HTTP_201_CREATED)
async def save_address(
    phone_and_address: PhoneAddressSchema, 
    redis_client: RedisClient
) -> ResponseSchema:
    await redis_client.set(
        name=phone_and_address._cache_name, value=phone_and_address.address,
        # cache expiration
        ex=timedelta(days=7)
    )
    return ResponseSchema(client_phone=phone_and_address.phone, client_address=phone_and_address.address)


@router.put('', responses={status.HTTP_404_NOT_FOUND: {"detail": "Not Found"}})
async def update_address(
    phone_and_address: Annotated[PhoneAddressSchema, Depends(verify_body_cache_name)], 
    redis_client: RedisClient
) -> ResponseSchema:
    await redis_client.set(
        name=phone_and_address._cache_name, value=phone_and_address.address,
        # cache expiration
        ex=timedelta(days=7)
    )
    return ResponseSchema(client_phone=phone_and_address.phone, client_address=phone_and_address.address)


@router.delete('', status_code=status.HTTP_204_NO_CONTENT)
async def delete_address(
    phone: Annotated[PhoneSchema, Depends(verify_query_cache_name)],
    redis_client: RedisClient
):
    await redis_client.delete(phone._cache_name)
    return Response(status_code=status.HTTP_204_NO_CONTENT)