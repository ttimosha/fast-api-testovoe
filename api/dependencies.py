import redis.asyncio as redis
from typing import Annotated
from fastapi import Depends, Query, Body
from api.config import REDIS_CONNECTION_POOL
from api.schemas import PhoneAddressSchema, PhoneSchema
from api.utils import verify_cache_name


async def get_redis_client():
    async with redis.Redis(connection_pool=REDIS_CONNECTION_POOL) as client:
        yield client

RedisClient = Annotated[redis.Redis, Depends(get_redis_client)]


async def verify_query_cache_name(redis_client: RedisClient, phone: PhoneSchema = Query()):
    return await verify_cache_name(phone, redis_client)

async def verify_body_cache_name(redis_client: RedisClient, body: PhoneAddressSchema = Body()):
    return await verify_cache_name(body, redis_client)