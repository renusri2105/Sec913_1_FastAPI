#  pip install fastapi uvicorn
# uvicorn main:app --reload

# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  
app = FastAPI()
# Enable CORS (important for React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/products")
def get_products():
    return [
        {"name": "Laptop", "price": 62000},
        {"name": "Mobile", "price": 20000},
        {"name": "Tablet", "price": 41000},
    ]

@app.get("/welcome")
def get_welcome():
    return {"message": "Welcome to sec913!"}
    