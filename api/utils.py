from fastapi import HTTPException

async def verify_cache_name(obj, redis_client):
    if not await redis_client.exists(obj._cache_name):
        raise HTTPException(status_code=404)
    
    return obj