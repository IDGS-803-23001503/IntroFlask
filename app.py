from flask import Flask, render_template, request

app = Flask(__name__)

#
@app.route('/')
def home():
    titulo = "Bienvenido a la App"
    lista = ["Elemento 1", "Elemento 2", "Elemento 3"]
    return render_template('index.html', titulo=titulo, lista=lista)

@app.route('/hola')
def hola():
    return "Hola Mundo" 

# este seria como 
@app.route("/user/<string:nombre>")
def usuario(nombre):
    return f"Hola, {nombre}!"


#

@app.route('/numero/<int:numero>')
def numero(numero):
    return f"El numero es: {numero}"

@app.route('/user/<int:id>/<string:nombre>')
def username(id, nombre):
    return f"<h1>ID: {id}, Nombre: {nombre}</h1>"

# la ruta es /suma/num1/num2/
@app.route('/suma/<float:num1>/<float:num2>/')
def suma(num1, num2):
    return f"La suma es: {num1 + num2}"

# Rutas con valores por defecto
@app.route('/default/')
@app.route('/default/<string:nombre>')
def default(nombre="juan"):
    return f"<h1>Hola, {nombre}!</h1>"

@app.route('/operacionesbas')
def operacionesbas():
    return render_template('operasBas.html')

@app.route('/resultado', methods=['POST'])
def resultado():
    num1 = float(request.form['num1'])
    num2 = float(request.form['num2'])
    operacion = request.form['operacion']
    if operacion == 'suma':
        resultado = num1 + num2
    elif operacion == 'resta':
        resultado = num1 - num2
    elif operacion == 'multiplicacion':
        resultado = num1 * num2
    elif operacion == 'division':
        if num2 != 0:
            resultado = num1 / num2
        else:
            resultado = "Error: División por cero"
    else:
        resultado = "Operación no válida"
    return render_template('resultado.html', resultado=resultado, num1=num1, num2=num2, operacion=operacion)

@app.route('/usuarios')
def usuarios():
    return render_template('usuarios.html')

@app.route('/alumnos')
def alumnos():
    return render_template('alumnos.html')




if __name__ == '__main__':
    # esto es para activar los cambios sin reiniciar el servidor
    app.run(debug=True)


