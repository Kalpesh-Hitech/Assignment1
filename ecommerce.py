from fastapi import FastAPI
# import fastapi
from pydantic import BaseModel

app=FastAPI()

class User(BaseModel):
    id:int
    name:str
    email:str

class Product(BaseModel):
    id:int
    name:str
    price:float
    category:str
    in_stock:bool



products = [
    {"id": 1, "name": "Laptop", "price": 60000, "category": "electronics", "in_stock": True},
    {"id": 2, "name": "Phone", "price": 30000, "category": "electronics", "in_stock": False},
    {"id": 3, "name": "Shoes", "price": 2000, "category": "fashion", "in_stock": True},
    {"id": 4, "name": "Tablet", "price": 25000, "category": "electronics", "in_stock": True},
    {"id": 5, "name": "Headphones", "price": 1500, "category": "electronics", "in_stock": True},
    {"id": 6, "name": "T-Shirt", "price": 800, "category": "fashion", "in_stock": False},
    {"id": 7, "name": "Washing Machine", "price": 40000, "category": "home_appliances", "in_stock": True},
    {"id": 8, "name": "Refrigerator", "price": 50000, "category": "home_appliances", "in_stock": True},
    {"id": 9, "name": "Watch", "price": 3500, "category": "accessories", "in_stock": False},
    {"id": 10, "name": "Backpack", "price": 1200, "category": "fashion", "in_stock": True},
    {"id": 11, "name": "Keyboard", "price": 1000, "category": "electronics", "in_stock": True},
    {"id": 12, "name": "Mouse", "price": 700, "category": "electronics", "in_stock": True},
    {"id": 13, "name": "Microwave Oven", "price": 15000, "category": "home_appliances", "in_stock": False},
    {"id": 14, "name": "Jeans", "price": 1800, "category": "fashion", "in_stock": True},
    {"id": 15, "name": "Smart TV", "price": 55000, "category": "electronics", "in_stock": True},
]

users = [
    {"id": 1, "name": "Rahul", "email": "rahul@gmail.com"},
    {"id": 2, "name": "Priya", "email": "priya@gmail.com"},
    {"id": 3, "name": "Amit", "email": "amit@gmail.com"},
    {"id": 4, "name": "Sneha", "email": "sneha@gmail.com"},
    {"id": 5, "name": "Karan", "email": "karan@gmail.com"},
    {"id": 6, "name": "Neha", "email": "neha@gmail.com"},
    {"id": 7, "name": "Vikram", "email": "vikram@gmail.com"},
    {"id": 8, "name": "Anjali", "email": "anjali@gmail.com"},
    {"id": 9, "name": "Rohit", "email": "rohit@gmail.com"},
    {"id": 10, "name": "Pooja", "email": "pooja@gmail.com"}
]



@app.get("/")
def home():
    return {"message":"Welcome to Product Api"}

@app.get("/users")
def customers():
    return {"users":users}

@app.get("/users/{user_id}")
def find_by_userid(user_id:int):
    for data in users:
        user:User=User(**data)
        if(user.id==user_id):
            return {"User":user}
    return {"Not Found":"User Not Found"}

@app.get("/products")
def products_(category:str | None=None,in_stock:bool | None=None):
    product_bucket=[]
    for data in products:
        product:Product=Product(**data)
        if(category!=None and in_stock!=None):
            if(product.category==category and product.in_stock==in_stock):
                product_bucket.append(product)
        elif(category!=None):
            if(product.category==category):
                product_bucket.append(product)
        elif(in_stock!=None):
            if(product.in_stock==in_stock):
                product_bucket.append(product)
    if len(product_bucket)>0:
        return {"total":len(product_bucket),"filtered products":product_bucket}
    return {"total":len(products),"product":products}

@app.get("/products/{product_id}")
def find_by_product_id(product_id:int):
    for data in products:
        product:Product=Product(**data)
        if(product.id==product_id):
            return {"Product":product}
    return {"Not Found":"Product Not Found"}

@app.get("/product/price_range")
def price_range(min_price:int =1000 ,max_price:int=5000):
    product_bucket=[]
    if(min_price>max_price):
        return {"Filter_error":"Filter lagana bhi nai aata!!!"}
    for data in products:
        product:Product=Product(**data)
        if(product.price>=min_price and product.price<max_price):
            product_bucket.append(product)
    return {"Price_Range Products":product_bucket}

@app.get("/product_sort")
def sort_by_price(sort_by:str| None=None):
        
    if(sort_by=="price"):
        return sorted(products,key=lambda x:x["price"])
    elif(sort_by=="-price"):
        return sorted(products,key=lambda x:x["price"],reverse=True)
    else:
        return {"products":products}
@app.get("/products_limit")
def sort_by_limit(limit:int):
        product_bucket=[]
        for i in range(0,limit):
            data=products[i]
            product:Product=Product(**data)
            product_bucket.append(product)
        return {"total":product_bucket}




    # return {"Price_Range Products":product_bucket}