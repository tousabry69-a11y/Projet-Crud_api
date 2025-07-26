# Projet CRUD API - 24-07-2025

Ce projet est une application web construite avec **Flask**, permettant de gérer une base de données de clients. Elle inclut un système d'authentification (inscription / connexion), une interface graphique HTML/CSS, et un CRUD (Create, Read, Update, Delete) sur les données stockées.

## Fonctionnalités

- Authentification avec Flask-Login (connexion, déconnexion, inscription)
- Gestion des clients : ajout, modification, suppression
- Interface utilisateur (HTML/CSS)
- API REST pour les opérations CRUD
- Base de données SQLite intégrée via SQLAlchemy
- Gestion des sessions et protection des routes

---

## Structure du projet

```plaintext
projet-crud-api/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│   ├── auth/
│   │   ├── routes.py
│	│	├── static
│   │	│	└── css/
│	│	│		└── style.css
│   │   └── images/
│   │             ├── icon-edit-svgrepo-com.svg
│   │             ├── icon-trash-svgrepo-com.svg
│   │             └── logo_olist.png
│   └── templates/
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       ├── client_form.html
│       └── client_list.html
├── add_column_created_at.py
├── config.py
├── data.db
├── run.py
└── requirements.txt
```

## Installation

1. **Cloner le projet**  
   
```bash
git clone https://github.com/ton-utilisateur/projet-crud-api.git
cd projet-crud-api
```

2. **Créer un environnement virtuel**  
 
```bash
python -m venv venv
```

3. **Activer l'environnement virtuel**  

- Sous Windows PowerShell :
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.venv\Scripts\Activate.ps1
```

- Sous CMD :
```cmd
venv\Scripts\activate.bat
```

- Sous macOS/Linux :
```bash
source venv/bin/activate
```

4. **Installer les dépendances**  
   
```bash
pip install -r requirements.txt
```

5. **Lancer le serveur**  
   
```bash
flask run
```

L'application sera accessible à l'adresse : [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Liste des dépendances

```txt
blinker==1.9.0
click==8.2.1
colorama==0.4.6
Flask==3.1.1
Flask-Login==0.6.3
Flask-SQLAlchemy==3.1.1
greenlet==3.2.3
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.2
SQLAlchemy==2.0.41
typing_extensions==4.14.1
Werkzeug==3.1.3
```

## Auteurs

Projet réalisé par **Sabry T.** et **Mina G.** dans le cadre de la formation [Développeur IA - Simplon](https://simplon.co).
