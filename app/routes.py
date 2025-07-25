from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_required
from .models import Client
from . import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return redirect(url_for('main.client_list'))

@main.route('/clients')
@login_required
def client_list():
    page = request.args.get('page', 1, type=int)
    clients = Client.query.order_by(Client.created_at.desc()).paginate(page=page, per_page=20)
    return render_template('client_list.html', clients=clients)

@main.route('/clients/add', methods=['GET', 'POST'])
@login_required
def add_client():
    if request.method == 'POST':
        client = Client(
            customer_unique_id=request.form['customer_unique_id'],
            order_id_count=request.form['order_id_count'],
            review_score_mean=request.form['review_score_mean'],
            product_id_count=request.form['product_id_count'],
            total_payment_value_sum=request.form['total_payment_value_sum'],
            review_score_mean_1=request.form['review_score_mean_1'],
            customer_zip_code_prefix_last=request.form['customer_zip_code_prefix_last']
        )
        db.session.add(client)
        db.session.commit()
        return redirect(url_for('main.client_list'))
    return render_template('client_form.html', client=None)

@main.route('/clients/edit/<string:id>', methods=['GET', 'POST'])
@login_required
def edit_client(id):
    client = Client.query.get_or_404(id)
    if request.method == 'POST':
        client.customer_unique_id = request.form['customer_unique_id']
        client.order_id_count = request.form['order_id_count']
        client.review_score_mean = request.form['review_score_mean']
        client.product_id_count = request.form['product_id_count']
        client.total_payment_value_sum = request.form['total_payment_value_sum']
        client.review_score_mean_1 = request.form['review_score_mean_1']
        client.customer_zip_code_prefix_last = request.form['customer_zip_code_prefix_last']
        db.session.commit()
        return redirect(url_for('main.client_list'))
    return render_template('client_form.html', client=client)

@main.route('/clients/delete/<string:id>')
@login_required
def delete_client(id):
    client = Client.query.get_or_404(id)
    db.session.delete(client)
    db.session.commit()
    return redirect(url_for('main.client_list'))