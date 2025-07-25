from app import create_app, db
from sqlalchemy import text

app = create_app()

with app.app_context():
    try:
        db.session.execute(text("ALTER TABLE clients ADD COLUMN created_at DATETIME"))
        db.session.commit()
        print("✅ Colonne 'created_at' ajoutée avec succès.")
    except Exception as e:
        print("❌ Erreur :", e)
