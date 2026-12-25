from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)

class Specifications(BaseModel):
    size: str
    color: str
    material: str

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    specifications: Specifications


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

class ProductDetailResponse(ProductResponse):
    specifications: Specifications


@app.post('/product', status_code=status.HTTP_201_CREATED)
def product_post(product: Product):
    global product_id_counter
    product_dict = product.model_dump()
    product_dict["id"] = product_id_counter
    product_id_counter+=1
    product_list.append(product_dict)
    return {
    'message': 'Product added successfully',
    **product_dict
}

@app.get('/products', response_model=list[ProductResponse])
def products_get():
    return product_list


@app.get('/product/{product_id}', response_model=ProductDetailResponse)
def produt_get(product_id: int):
    for product in product_list:
        if product['id'] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


# END
