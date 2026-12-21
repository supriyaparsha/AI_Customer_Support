
from sqlalchemy import Column, Integer, String, Float

from database.db import Base


class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(String, index=True)

    product_name = Column(String)

    amount = Column(Float)

    order_status = Column(String)

    delivery_status = Column(String)

    refund_status = Column(
        String,
        default="Not Requested"
    )


class Customer(Base):

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(
        String,
        unique=True,
        index=True
    )

    customer_name = Column(String)

    email = Column(String)
