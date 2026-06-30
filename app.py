from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'clave_secreta_agroclima'  # Requerido para usar sesiones de Flask [cite: 27, 136]


@app.route('/')
def index():
    return "¡Servidor de AgroClima Play funcionando con éxito!"


if __name__ == '__main__':
    app.run(debug=True)