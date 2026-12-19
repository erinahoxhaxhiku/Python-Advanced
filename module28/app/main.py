from fastapi import FastAPI, Depends,HTTPException
from typing import List, Optional
from crud import create_item,get_items,get_item,delete_item,update_item
from models import Item
from security import get_api_key

app=FastAPI()

@app.post('/item',response_model=int)
def create_new_item(item:Item,api_key:str=Depends(get_api_key)):
    return create_item(item)

@app.get('/items',response_model=List[Item])
def read_all_items(api_key:str= Depends(get_api_key)):
    return get_items()

@app.get('/items/{id}',response_model=Optional[Item])
def read_an_items(id:int,api_key:str= Depends(get_api_key)):
    item= get_items(id)
    if not item:
        raise HTTPException(status_code=404,detail="Not found")
    return item

@app.put('/item/{id}',response_model=bool)
def update_an_item(id:int,item:Item,api_key:str=Depends(get_api_key)):
    return update_item(id=id,item=item)

@app.delete(path='/item/{id}',response_model=bool)
def delete_an_item(id:int,api_key:str=Depends(get_api_key)):
    return delete_item(id=id)




