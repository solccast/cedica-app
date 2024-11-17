from flask import current_app
import requests

def verificar_recaptcha(token):
    url = 'https://www.google.com/recaptcha/api/siteverify'

    response = requests.post(url, data={
        "secret": current_app.config['RECAPTCHA_SECRET_KEY'],
        "response": token
    })

    result = response.json()

    return result.get('success', False)