from venv import create

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from sqlmodel import create_engine, SQLModel

from OrderServiceModule.OrderService import OrderService, OrderValidationError, OrderNotFound

# Generate Database
engine = create_engine("sqlite:///orders.db")
def init_db():
    SQLModel.metadata.create_all(engine)
# Initialize db and service
init_db()
service = OrderService(engine=engine)

# Generate API
app = FastAPI()

class OrderIn(BaseModel):
    product: str
    amount: int

class OrderOut(BaseModel):
    id: int
    product: str
    amount: int
    status: str
    high_value: bool

@app.post("/orders", response_model=OrderOut)
def create_order(order: OrderIn):
    try:
        order_id = service.add_order(order.dict())
        o = service.get_order(order_id)
        return o.__dict__
    except OrderValidationError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/orders/{order_id}", response_model=OrderOut)
def get_order(order_id: int):
    try:
        o = service.get_order(order_id)
        return o.__dict__
    except OrderNotFound:
        raise HTTPException(status_code=404, detail="Order not found")

@app.get("/orders", response_model=List[OrderOut])
def list_order():
    return [order.__dict__ for order in service.list_orders()]

@app.post("/orders/{order_id}/cancel", response_model=OrderOut)
def cancel_order(order_id: int):
    try:
        service.cancel_order(order_id)
        return service.get_order(order_id)
    except OrderNotFound as e:
        return HTTPException(status_code=404, detail=str(e))