from fastapi import FastAPI, status
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class ProductSpecification(BaseModel):
    size: str
    color: str
    material: str

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    specifications: ProductSpecification

@app.post('/product', status_code=status.HTTP_201_CREATED)
def product_add(product: Product):
    global product_id_counter
    product_dict = product.model_dump()
    product_dict["id"] = product_id_counter
    product_id_counter+=1
    product_list.append(product_dict)
    return {'message': 'Product added successfully', "product": product_dict}

@app.get('/products')
def list_data():
    return {"products": product_list}
# END
