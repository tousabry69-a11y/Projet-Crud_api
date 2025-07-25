from . import db
from flask_login import UserMixin
from . import login_manager
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))

class Client(db.Model):
    __tablename__ = 'clients'
    customer_unique_id = db.Column(db.String(100), primary_key=True)
    order_id_count = db.Column(db.Integer)
    review_score_mean = db.Column(db.Float)
    product_id_count = db.Column(db.Integer)
    total_payment_value_sum = db.Column(db.Float)
    review_score_mean_1 = db.Column(db.Float)
    customer_zip_code_prefix_last = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)