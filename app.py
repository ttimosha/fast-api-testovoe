import uvicorn
from api.config import settings

if __name__ == '__main__':
    uvicorn.run(
        'api.main:app', 
        host='0.0.0.0', 
        port=8080,
        # "workers" flag is ignored when reloading is enabled
        reload=settings.reload,
        # воркеров не должно быть больше чем partitions в топике
        workers=settings.number_of_workers
    )