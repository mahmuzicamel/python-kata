from distutils.core import setup

from Foo.main import order
from OrderServiceModule.Order import Order
from sqlmodel import Session, select

class OrderService:
    high_value_order = 1000

    def __init__(self, engine):
        self.engine = engine

    def add_order(self, order_dict: dict) -> int:
        if not order_dict['product']:
            raise OrderValidationError('Missing product')

        if not order_dict.get('amount'):
            raise OrderValidationError('Missing amount')

        if order_dict['amount'] <= 0:
            raise OrderValidationError('Amount cannot be below 0')

        order = Order(product=order_dict['product'],
                      amount=order_dict['amount'],
                      high_value=(order_dict['amount'] >= self.high_value_order),
                      status="open")

        with Session(self.engine) as session:
            session.add(order)
            session.commit()
            session.refresh(order)
            return order.order_id

    def get_order(self, order_id: int) -> Order:
        with Session(self.engine) as session:
            order = session.get(Order, order_id)
            if not order:
                raise OrderNotFound()
            return order

    def list_orders(self) -> list[Order]:
        with Session(self.engine) as session:
            all_orders = session.exec(select(Order)).all()
            if not all_orders:
                raise OrderNotFound()
            return all_orders

    def cancel_order(self, order_id: int) -> None:
        order = self.get_order(order_id=order_id)
        with Session(self.engine)

class OrderValidationError(Exception): pass


class OrderNotFound(Exception): pass


class OrderStatusError(Exception): pass
