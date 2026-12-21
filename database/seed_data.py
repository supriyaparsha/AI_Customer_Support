
from database.db import Base, engine, SessionLocal
from database.models import Customer, Order


def seed_database():

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:

        existing = db.query(Order).first()

        if existing:
            print("Sample data already exists.")
            return

        customers = [
            Customer(
                customer_id="C101",
                customer_name="Rahul",
                email="rahul@example.com"
            ),
            Customer(
                customer_id="C102",
                customer_name="Priya",
                email="priya@example.com"
            )
        ]

        orders = [
            Order(
                id=1001,
                customer_id="C101",
                product_name="Laptop",
                amount=65000,
                order_status="Shipped",
                delivery_status="In Transit"
            ),
            Order(
                id=1002,
                customer_id="C102",
                product_name="Mobile",
                amount=25000,
                order_status="Delivered",
                delivery_status="Delivered"
            )
        ]

        db.add_all(customers)
        db.add_all(orders)

        db.commit()

        print("Database seeded successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
