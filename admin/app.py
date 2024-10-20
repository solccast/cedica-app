#Entrypoint de la app
from src.web import create_app

app = create_app(env='development')

if __name__ == "__main__":
    app.run(debug=True)