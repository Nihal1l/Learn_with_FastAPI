from fastapi import FastAPI, Query, Form, File, UploadFile
from enum import Enum
from typing import Optional, Union
from pydantic import BaseModel

app = FastAPI()

class schema1(BaseModel):
    id: int
    name: str

@app.get("/")
def read_root():
    return {"message": "Hello World"}



#path parameter example
@app.get("/items/{item_id}")
async def path(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

#query parameter example
@app.get("/users/")
async def query(skip: int = 0, limit: str = Query(default=10, min_length=1, max_length=2)):
    return {"skip": skip, "limit": limit}

#enum parameter example

class ItemEnum(str, Enum):
    OPTION_A = "option_a"
    OPTION_B = "option_b"
    OPTION_C = "option_c"
@app.get("/items_enum/{item_enum}")
async def read_item_enum(item_enum: ItemEnum):
    return {"item_enum": item_enum}

#request body example
@app.post("/items/")
async def create_item(item: schema1):
    return {"item": item}

#optional and union type example
@app.get("/optional_union/")
async def optional_union(param1: Optional[str] = None, param2: Optional[int] = None, param3: Optional[Union[str, int]] = None):
    return {"param1": param1, "param2": param2, "param3": param3}   

#form data example
@app.post("/items/form/")
async def create_item_form(name: str = Form(...), age: int = Form(...)):
    return {"name": name, "age": age}

class ItemModel(BaseModel):
    id: int
    name: str


@app.post("/item_model/form/")
async def create_item_model_form(item: ItemModel):
    return {"item": item}


#file length example
@app.post("/file_length/")
async def file_length(file: bytes = File(...)):
    return {"file_size": len(file)}

#file upload example
@app.post("/uploadfile/")
async def upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}

#file+form data example
@app.post("/uploadfile/form/")
async def upload_file_form(file: UploadFile = File(...), name: str = Form(...)):
    return {"filename": file.filename, "name": name}


# @app.post("/uploadfiles/")
# async def upload_files(files: list[UploadFile] = File(...)):
#     filenames = [file.filename for file in files]
#     return {"filenames": filenames}
