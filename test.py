from app import create_app, db
from app.models import Client

app = create_app()

with app.app_context():
    clients = Client.query.all()
    print(f"Nombre de clients : {len(clients)}")
    for c in clients:
        print(c.customer_unique_id, c.total_payment_value_sum)
