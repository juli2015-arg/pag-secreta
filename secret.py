from flask import Flask, render_template
import random
app = Flask(__name__)

@app.route("/papa")
def hello_world():
    return '<h1>Hello, World!</h1>'

@app.route("/pera")
def bye_world():
    return '<h1>Bye, World!</h1>'

@app.route("/random")
def random_world():
    facts_list = [
        "Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma...",
        "Según un estudio realizado en 2018, más del 50% de las personas se consideran dependientes..."
    ]
    return f"<p>{random.choice(facts_list)}</p>"

# Esta ruta maneja tu página principal
@app.route("/")
def julipro_world():
    return render_template("index.html")


@app.route("/secret")
def pagina_secreta():
    opciones = ["🪙 ¡Salió CARA!", "🪙 ¡Salió CRUZ!"]
    resultado = random.choice(opciones)
    return f'''
    <html>
        <body style="text-align: center; background-color: #f0f0f0; font-family: sans-serif; padding-top: 50px;">
            <h1>🤫 ¡Bienvenido a la página secreta!</h1>
            <h2>{resultado}</h2>
            <br>
            <p>Prueba recargar la página para lanzar la moneda otra vez.</p>
            <a href="/">Volver al inicio</a>
        </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
