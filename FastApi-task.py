from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EchoData(BaseModel):
    message : str 

@app.get('/health')
async def health():
    return{'status':'healthy ......'}


@app.get('/hello')
async def hello(name : str = 'world'):
    return{'message' : f'hello ........{name}'}


@app.post('/echo')
async def echo(data :EchoData):
    return{'echo.........' :data.message}

