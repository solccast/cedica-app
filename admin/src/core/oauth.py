from authlib.integrations.flask_client import OAuth

oauth = OAuth()


def init_app(app):
    oauth.register(
        name="google",
        server_metadata_url=app.config["CONF_URL"],
        client_kwargs={"scope": "openid email profile"}
    )
        
    oauth.init_app(app)
    return app
