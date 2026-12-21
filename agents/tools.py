
from langchain_core.tools import tool
from database.db import SessionLocal
from database.models import Order


@tool
def get_order_details(order_id: int):
    """Retrieve order information using an order ID."""

    db = SessionLocal()

    try:

        order = db.query(Order).filter(
            Order.id == order_id
        ).first()

        if not order:
            return "Order not found."

        return {
            "order_id": order.id,
            "product": order.product_name,
            "amount": order.amount,
            "order_status": order.order_status,
            "delivery_status": order.delivery_status,
            "refund_status": order.refund_status
        }

    finally:
        db.close()


@tool
def check_refund_eligibility(order_id: int):
    """Check whether an order is eligible for a refund."""

    db = SessionLocal()

    try:

        order = db.query(Order).filter(
            Order.id == order_id
        ).first()

        if not order:
            return "Order not found."

        if order.order_status != "Delivered":
            return "Refund is not eligible because the order is not delivered."

        if order.refund_status != "Not Requested":
            return "A refund request already exists or has been processed."

        return (
            f"Order {order_id} is eligible for a refund request. "
            "Customer confirmation is required before submitting it."
        )

    finally:
        db.close()


@tool
def create_refund_request(order_id: int):
    """
    Create a refund request after the customer has
    explicitly confirmed the action.
    """

    db = SessionLocal()

    try:

        order = db.query(Order).filter(
            Order.id == order_id
        ).first()

        if not order:
            return "Order not found."

        if order.order_status != "Delivered":
            return "Refund cannot be requested for this order."

        if order.refund_status != "Not Requested":
            return "Refund request already exists."

        order.refund_status = "Requested"

        db.commit()

        return f"Refund request created for order {order_id}."

    finally:
        db.close()
