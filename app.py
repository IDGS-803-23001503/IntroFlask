from flask import Flask, render_template

app = Flask(__name__)

#
@app.route('/')
def home():
    return render_template('index.html')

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

@app.route('/operas/')
def operas():
    return '''
    <form>
        <label for "name"> Name:</label>
        <div class="input-group mb-3">
  <span class="input-group-text" id="basic-addon1">@</span>
  <input type="text" class="form-control" placeholder="Nombre" aria-label="Nombre" aria-describedby="basic-addon1">
</div>

        <label for="name"> apaterno:</label>
       <div class="input-group mb-3">
  <span class="input-group-text" id="basic-addon1">@</span>
  <input type="text" class="form-control" placeholder="Apellido Paterno" aria-label="Apellido Paterno" aria-describedby="basic-addon1">
</div>

        <button > enviar </button>

    </form>
    '''




if __name__ == '__main__':
    # esto es para activar los cambios sin reiniciar el servidor
    app.run(debug=True)


