from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes import users


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(users.router)


@app.get("/")
def root():
    return {"message": "Welcome to the RBAC API"}


# @app.get("/products")
# def get_products():
#     return products


# @app.post("/products")
# def add_product(name: str):
#     product = {"id": len(products) + 1, "name": name}
#     products.append(product)
#     return product


# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="[IP_ADDRESS]", port=8000)
