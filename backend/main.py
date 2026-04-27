from fastapi import FastAPI
from router import router
import uvicorn
from middleware import log_process_time

app = FastAPI()

app.include_router(router)
app.middleware('http')(log_process_time)

if __name__ == "__main__":
    uvicorn.run(app, host = '0.0.0.0', port = 8000)