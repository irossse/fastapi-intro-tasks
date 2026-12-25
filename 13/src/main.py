from fastapi import FastAPI, status, Query, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class ProductSpecifications(BaseModel):
    size: str
    color: str
    material: str

class ProductCreate(BaseModel):
    name: str
    price: float = Field(gt=0)
    specifications: ProductSpecifications

class ProductUpdate(BaseModel):
    name: str | None =None
    price: float | None = Field(default=None, gt=0)
    specifications: ProductSpecifications | None =None

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

class ProductDetailResponse(ProductResponse):
    specifications: ProductSpecifications

@app.post("/products", status_code=status.HTTP_201_CREATED, response_model=ProductDetailResponse)
def post_create(product: ProductCreate):
    global product_id_counter
    product_dict = product.model_dump()
    product_dict["id"] = product_id_counter
    product_id_counter+=1
    product_list.append(product_dict)
    return product_dict

@app.get('/products', response_model=list[ProductResponse])
def get_prod(min_price: float | None = Query(default=None, ge=0)):
    list_min_price=[]
    if min_price!=None:
        for element in product_list:
            if element["price"]>=min_price:
                list_min_price.append(element)
                
        return list_min_price
    else:
        return product_list

@app.patch('/products/{product_id}', response_model=ProductDetailResponse)
def patch_product(product_update: ProductUpdate, product_id: int):
    product_update_dict = product_update.model_dump(exclude_unset=True)
    for element in product_list:
        if element["id"] == product_id:
            element.update(product_update_dict)
            return element

    raise HTTPException(status_code=404, detail="Product not found")



# END
