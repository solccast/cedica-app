from flask import current_app

def recibir_documento(request):
    print(request.files)
    
    client = current_app.storage._client
    res = client.put_object(
        "grupo12",
        request.files["titulo"].filename,
        request.files["titulo"],
        request.files["titulo"].content_length,
        request.files["titulo"].content_type,
    )

    print(res.object_name + " subido correctamente")

        