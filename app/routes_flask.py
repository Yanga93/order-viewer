from flask import Blueprint, render_template
from .database import SessionLocal
from .models import Order

flask_bp = Blueprint("flask_bp", __name__, template_folder="templates")

@flask_bp.route("/")
def order_list():
    db = SessionLocal()
    orders = db.query(Order).all()
    db.close()
    return render_template("orders.html", orders=orders)
