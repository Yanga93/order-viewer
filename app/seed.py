import random
from datetime import datetime, timedelta
from .database import Base, engine, SessionLocal
from .models import Order, OrderItem

statuses = ["Pending", "Processing", "Shipped", "Cancelled"]
products = ["Laptop", "Phone", "Headphones", "Keyboard", "Mouse", "Monitor"]

def seed_data():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    for i in range(50):
        order = Order(
            customer=f"Customer {i+1}",
            status=random.choice(statuses),
            total=0.0,
            created_date=datetime.utcnow() - timedelta(days=random.randint(0, 30))
        )
        db.add(order)
        db.flush()

        total_amount = 0
        for _ in range(random.randint(1, 4)):
            price = round(random.uniform(50, 500), 2)
            qty = random.randint(1, 3)
            item = OrderItem(
                order_id=order.id,
                product_name=random.choice(products),
                quantity=qty,
                price=price
            )
            db.add(item)
            total_amount += price * qty

        order.total = round(total_amount, 2)
    db.commit()
    db.close()

if __name__ == "__main__":
    seed_data()
