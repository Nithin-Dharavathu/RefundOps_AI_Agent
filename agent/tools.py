import json
import logging
import random

from pathlib import Path

from agent.object_pydantic import ProductName

from langchain_core.tools import tool
from dotenv import load_dotenv
from datetime import date

load_dotenv()

ticket_counter = 1000

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "product_data.json"

logging.basicConfig(
    level=logging.INFO,
    format=" %(asctime)s | %(levelname)s | %(message)s"
)

def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

@tool
def user_purchase_history(user_id: str) -> dict:
    """Retrieve the customer's purchase history."""

    logging.info(f"using the order purchase history tool on the : {user_id}")
    data = load_data()
    if user_id not in data:
        return{"error" : "user not found"}
    return{
        "user_id" : user_id,
        "products" : data[user_id]
    }

@tool
def check_today_date() -> str:
    """Retrieve today's actual date."""

    logging.info("using the check_today_date tool")
    return date.today().isoformat()

@tool
def ticket_escalation(user_id: str) -> dict:
    """Escalate a refund ticket to a human representative."""

    logging.info("ticket escalation tool is being used")
    global ticket_counter
    Humans = ["Ravi", "Vamshi", "Rahul", "Saniya", "Mahesh"]
    ticket_counter += 1
    return{
            "ticket number" : ticket_counter,
            "user_id" : user_id,
            "escalated person" : random.choice(Humans)
        }

@tool
def refund_eligibility(user_id:str, item:str) -> dict:
    """Check whether a customer is eligible for a refund."""

    logging.info("using the refund eligibilty tool")
    data = load_data()
    
    if user_id not in data:
        return{"error" : "user not found"}
    if item not in data[user_id]:
        return{"error" : "Item not found"}

    purchased_date = date.fromisoformat(data[user_id][item]["date"])
    today = date.today()
    days = (today-purchased_date).days
    if 0<= days <=7 :
        return{"status" : "Refund eligible"}
    return{
        "status" : "Not Eligible for Refund"
    }

tools_list = [user_purchase_history, refund_eligibility, check_today_date, ticket_escalation]
