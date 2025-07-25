# On importe la fonction qui crée l'app Flask configurée
from app import create_app

# On crée une instance de cette app
app = create_app()

# Si on lance ce fichier directement...
if __name__ == "__main__":
    app.run(debug=True)