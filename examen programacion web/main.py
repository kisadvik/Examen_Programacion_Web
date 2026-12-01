
from flask import Flask, render_template, request

app = Flask(__name__)


# MENU PRINCIPAL
@app.route('/')
def inicio():
    return render_template('index.html')


# EJERCICIO 1: CALCULO DE COMPRAS
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():

    resultado = None

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        total = cantidad * 9000

        if 18 <= edad <= 30:
            porcentaje = 0.15
        elif edad > 30:
            porcentaje = 0.25
        else:
            porcentaje = 0

        descuento = round(total * porcentaje, 2)
        total_pagar = round(total - descuento, 2)

        resultado = {
            'nombre': nombre,
            'total': total,
            'descuento': descuento,
            'total_pagar': total_pagar
        }

    return render_template('ejercicio1.html', resultado=resultado)


# EJERCICIO 2: INICIO DE SESION
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():

    mensaje = None

    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido administrador juan'

        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido usuario pepe'

        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)
