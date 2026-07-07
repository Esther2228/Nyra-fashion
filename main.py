from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# temporary storage (like database)
cart_db = []

@app.get("/")
def home():
    return {"message": "NYRA backend working 💖"}

# 🛒 ADD TO CART API
@app.post("/add-to-cart")
def add_to_cart(item: dict):
    cart_db.append(item)
    return {"message": "Item added to cart", "cart": cart_db}

# 📦 GET CART ITEMS
@app.get("/cart")
def get_cart():
    return {"cart": cart_db}
orders_db = []

@app.post("/place-order")
def place_order(order: dict):

    import random

    tracking_id = "NYRA" + str(random.randint(10000,99999))

    order["tracking_id"] = tracking_id

    orders_db.append(order)

    return {
        "message": "Order placed successfully 💖",
        "tracking_id": tracking_id,
        "order": order
    }