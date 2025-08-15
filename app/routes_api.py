from fastapi import APIRouter
from typing import Optional
from sqlalchemy import func
from .database import SessionLocal
from .models import Order, OrderItem

api_router = APIRouter()

@api_router.get("/orders")
def get_orders(
    status: Optional[str] = None,
    min_total: Optional[float] = None,
    max_total: Optional[float] = None
):
    db = SessionLocal()
    query = db.query(Order)
    
    if status:
        query = query.filter(Order.status == status)
    if min_total is not None:
        query = query.filter(Order.total >= min_total)
    if max_total is not None:
        query = query.filter(Order.total <= max_total)

    orders = query.all()
    db.close()
    return [{"id": o.id, "customer": o.customer, "status": o.status, "total": o.total, "created_date": o.created_date} for o in orders]

@api_router.get("/orders/{order_id}")
def get_order_details(order_id: int):
    db = SessionLocal()
    order = db.query(Order).filter(Order.id == order_id).first()
    db.close()
    if not order:
        return {"error": "Order not found"}
    return {
        "id": order.id,
        "customer": order.customer,
        "status": order.status,
        "total": order.total,
        "created_date": order.created_date,
        "items": [{"product_name": i.product_name, "quantity": i.quantity, "price": i.price} for i in order.items]
    }

@api_router.get("/stats")
def get_stats(
    status: Optional[str] = None,
    min_total: Optional[float] = None,
    max_total: Optional[float] = None
):
    db = SessionLocal()
    query = db.query(Order)
    
    if status:
        query = query.filter(Order.status == status)
    if min_total is not None:
        query = query.filter(Order.total >= min_total)
    if max_total is not None:
        query = query.filter(Order.total <= max_total)

    count = query.count()
    total_sum = query.with_entities(func.sum(Order.total)).scalar() or 0
    db.close()
    return {"count": count, "total_sum": total_sum}
