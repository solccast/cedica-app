from flask import render_template


def not_found_error(e):
    kwargs = {
    "error_name": "404 Not Found Error",
    "error_description": "La url a la que quiere acceder no existe",
    "show_navbar": False,
    }
    return render_template("error_not_found.html", **kwargs), 404
