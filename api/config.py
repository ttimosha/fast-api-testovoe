from pydantic_settings import BaseSettings, SettingsConfigDict
import redis.asyncio as redis


class Settings(BaseSettings):
    # app
    reload: bool = False
    number_of_workers: int = 2
    # redis
    redis_port: int
    redis_host: str
    redis_user: str
    redis_password: str
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()

# Redis
REDIS_CONNECTION_POOL = redis.ConnectionPool(
    host=settings.redis_host, port=settings.redis_port, 
    username=settings.redis_user, password=settings.redis_password, 
    db=1, decode_responses=True
)

ADDRESS_CACHE = 'cache:phone:{phone}:address'