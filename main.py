from typing import Literal

import pydantic
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from lab7 import Lab7Coder
from lab8 import Coder as Lab8Coder
from lab9 import Coder as Lab9Coder
from utils import CoderInterface

app = FastAPI()


class EncodeRequest(pydantic.BaseModel):
    kind: Literal['lab7', 'lab8', 'lab9'] = pydantic.Field(description='Название лабораторной работы (алгоритма)')
    key: str = pydantic.Field(description='Ключ или текст-контейнер')
    open_text: str = pydantic.Field(description='Открытый текст, который нужно скрыть/зашифровать')


class DecodeRequest(pydantic.BaseModel):
    kind: Literal['lab7', 'lab8', 'lab9'] = pydantic.Field(description='Название лабораторной работы (алгоритма)')
    key: str = pydantic.Field(description='Ключ (если требуется алгоритмом)')
    encoded_text: str = pydantic.Field(description='Текст с зашифрованными/скрытыми данными')


class ResultResponse(pydantic.BaseModel):
    result: str = pydantic.Field(description='Результат выполнения (зашифрованный или расшифрованный текст)')


@app.get('/')
def read_root():
    return FileResponse('interface.html')


def get_coder(kind: str, key: str) -> CoderInterface:
    match kind:
        case 'lab7':
            return Lab7Coder(key)
        case 'lab8':
            return Lab8Coder(key)
        case 'lab9':
            return Lab9Coder(key)
        case _:
            # Используем HTTPException вместо обычного Exception,
            # чтобы клиент получил статус 400 Bad Request, а не 500 Internal Server Error
            raise HTTPException(status_code=400, detail=f'Неизвестный алгоритм: {kind}')


@app.post('/encode', response_model=ResultResponse)
def encode(request: EncodeRequest):
    coder = get_coder(request.kind, request.key)

    try:
        result = coder.encode(request.open_text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return ResultResponse(result=result)


@app.post('/decode', response_model=ResultResponse)
def decode(request: DecodeRequest):
    coder = get_coder(request.kind, request.key)

    try:
        result = coder.decode(request.encoded_text)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Ошибка декодирования: {str(e)}')

    return ResultResponse(result=result)
