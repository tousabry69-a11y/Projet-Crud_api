import csv
import sqlite3

# 🔧 Configuration
csv_file = "data_cust.db.csv"
sqlite_file = "data.db"
table_name = "Clients"

# 📦 Ouvre la connexion SQLite
conn = sqlite3.connect(sqlite_file)
cursor = conn.cursor()

# 📄 Lis le fichier CSV
with open(csv_file, newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    headers = next(reader)  # Première ligne = noms de colonnes

    # 🧱 Crée la table dynamiquement
    columns = ', '.join([f'"{col}" TEXT' for col in headers])
    cursor.execute(f'CREATE TABLE IF NOT EXISTS {table_name} ({columns});')

    # 📥 Insère les données
    for row in reader:
        placeholders = ', '.join(['?'] * len(row))
        cursor.execute(f'INSERT INTO {table_name} VALUES ({placeholders})', row)

# 💾 Sauvegarde et fermeture
conn.commit()
conn.close()

print(f"✅ Base de données SQLite '{sqlite_file}' générée avec succès.")
