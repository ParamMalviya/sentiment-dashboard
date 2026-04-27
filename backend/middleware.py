import time
import logging
from fastapi import Request

logger = logging.getLogger('uvicorn.error')

async def log_process_time(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    logger.info(f"Process time was {process_time} seconds")
    return response
