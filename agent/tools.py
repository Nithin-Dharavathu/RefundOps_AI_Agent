import json
import logging
from langchain.tools import tool
from object import ProductName

load_dotenv()

def load_data():
    with open("//data/product_data.json", "r",encoding="utf-8") as f:
        user_data = json.load(f)
        return user_data

@tool
def order_purchase_history(user_id: str) -> dict:
    "function is used for know the order purchase history"

    logging.info(f"using the order purchase history tool on the : {user_id}")
    data = load_data()
    if not user_id in data:
        return{"error" : "user not found"}
    return{
        "user_id" : user_id,
        "products" : data[user_id]
    }

