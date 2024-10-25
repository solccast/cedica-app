#Entrypoint de la app
from src.web import create_app

app = create_app(env="production")

if __name__ == "__main__":
    app.run(debug=True)