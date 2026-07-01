from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products", status_code= status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    for prd in products:
        if prd['code'] == product.code:
            raise HTTPException(
                status_code= 400,
                detail= 'Mã sản phẩm đã tồn tại'
            )
        
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }

# 2 test case để chứng minh API đang sai logic: 
# STT	|Dữ liệu gửi lên	|Kết quả hiện tại	        |Kết quả đúng mong muốn	            |Lỗi phát hiện
# 1	    |code = "SP001"	    |API vẫn tạo thêm sản phẩm	|Báo lỗi mã sản phẩm đã tồn tại	    |Không kiểm tra trùng mã sản phẩm
# 2	    |code = "SP002"	    |API vẫn tạo thêm sản phẩm	|Báo lỗi mã sản phẩm đã tồn tại	    |Không kiểm tra trùng mã sản phẩm