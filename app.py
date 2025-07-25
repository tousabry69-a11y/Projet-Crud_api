from flask import session, flash
from werkzeug.security import generate_password_hash, check_password_hash

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

app.secret_key = 'admin123'  # change-la en prod


def get_db_connection():
    conn = sqlite3.connect('data.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    if 'username' not in session:
        return redirect(url_for('login'))
    page = request.args.get('page', 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page

    conn = get_db_connection()
    clients = conn.execute(
        'SELECT * FROM clients ORDER BY rowid DESC LIMIT ? OFFSET ?', (per_page, offset)
    ).fetchall()

    total_clients = conn.execute('SELECT COUNT(*) FROM clients').fetchone()[0]
    conn.close()

    total_pages = (total_clients + per_page - 1) // per_page

    return render_template('index.html', clients=clients, page=page, total_pages=total_pages)

@app.route('/add', methods=['POST'])
def add_client():
    client_id = request.form['client_id']
    nb_commandes = request.form['nb_commandes']
    note_moyenne = request.form['note_moyenne']
    nb_produits = request.form['nb_produits']
    total_paiements = request.form['total_paiements']
    score_moyen = request.form['score_moyen']
    code_postal = request.form['code_postal']

    conn = get_db_connection()
    conn.execute('INSERT INTO clients VALUES (?, ?, ?, ?, ?, ?,?)',
                 (client_id, nb_commandes, note_moyenne, nb_produits, total_paiements, score_moyen, code_postal))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<client_id>')
def delete_client(client_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM clients WHERE customer_unique_id = ?', (client_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = generate_password_hash(password)

        conn = get_db_connection()
        try:
            conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed_password))
            conn.commit()
            flash('Inscription réussie, connecte-toi.')
            return redirect(url_for('login'))
        except:
            flash('Nom d’utilisateur déjà utilisé.')
        finally:
            conn.close()
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['username'] = username
            flash('Connexion réussie.')
            return redirect(url_for('index'))
        else:
            flash('Nom d’utilisateur ou mot de passe incorrect.')
    return render_template('login.html')

@app.route('/edit/<client_id>', methods=['GET', 'POST'])
def edit_client(client_id):
    conn = get_db_connection()
    if request.method == 'POST':
        order_id_count = request.form['order_id_count']
        review_score_mean = request.form['review_score_mean']
        product_id_count = request.form['product_id_count']
        total_payment_value_sum = request.form['total_payment_value_sum']
        review_score_mean_1 = request.form['review_score_mean_1']
        customer_zip_code_prefix_last = request.form['customer_zip_code_prefix_last']

        conn.execute('''
            UPDATE clients
            SET order_id_count = ?, review_score_mean = ?, product_id_count = ?, total_payment_value_sum = ?, review_score_mean_1 = ?, customer_zip_code_prefix_last = ?
            WHERE customer_unique_id = ?
        ''', (order_id_count, review_score_mean, product_id_count, total_payment_value_sum, review_score_mean_1, customer_zip_code_prefix_last, client_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    else:
        data = conn.execute('SELECT * FROM clients WHERE customer_unique_id = ?', (client_id,)).fetchone()
        conn.close()
        return render_template('edit_client.html', data=data)


@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Déconnecté.')
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
