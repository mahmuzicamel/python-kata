from sqlmodel import SQLModel, Field
class Order(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    product: str
    amount: int
    high_value: bool
    status: str = "open"