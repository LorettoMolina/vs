from flask import Flask
 
 
app = Flask(__name__)
@app.route('/')
def hola_mundo():
    mensaje = '''
   <h1>¡Bienvenidos a la calculadora de Python!</h1>
   <p>Para sumar, escribe en el navegador: 127.0.0.1:5000/sumar/10/20</p>
   <p>Para restar, escribe en el navegador: 127.0.0.1:5000/restar/10/20</p>
   <p>Para multiplicar, escribe en el navegador: 127.0.0.1:5000/multiplicar/10/20</p>
   <p>Para dividir, escribe en el navegador: 127.0.0.1:5000/dividir/10/20</p>
   <p>Para calcular el factorial, escribe en el navegador: 127.0.0.1:5000/factorial/5</p>
   <p>Para saber cuál es el número mayor y cuál el menor, escribe en el navegador: 127.0.0.1:5000/comparar/10/20</p>
   
 <hr>
   <footer style="background-color: #46520F; color: #ecf0f1; padding: 15px 0; text-align: center; position: absolute; bottom: 0; width: 100%;">
       <p><strong>Alumno:</strong> Loretto Daniel Molina Moncada</p>
       <p><strong>Grupo:</strong>5-D</p>
        <p><strong>Especialidad:</strong>Programacion</p>
       
       
      
      
   </footer>
   '''
    return mensaje


@app.route('/sumar/<int:num1>/<int:num2>')
def sumar(num1, num2):
    resultado = num1 + num2
    return f'La suma de {num1} y {num2} es {resultado}'


@app.route('/restar/<int:num1>/<int:num2>')
def restar(num1, num2):
    resultado = num1 - num2
    return f'La resta de {num1} y {num2} es {resultado}'


@app.route('/multiplicar/<int:num1>/<int:num2>')
def multiplicar(num1, num2):
    resultado = num1 * num2
    return f'La multiplicación de {num1} y {num2} es {resultado}'


@app.route('/dividir/<int:num1>/<int:num2>')
def dividir(num1, num2):
    if num2 == 0:
        return 'Error: No se puede dividir por cero.'
    else:
        resultado = num1 / num2
        return f'La división de {num1} entre {num2} es {resultado}'


@app.route('/factorial/<int:v1>')
def factorial(v1):
    fact = 1
    for x in range(1, v1 + 1):
        fact *= x
    return f'El factorial de {v1} es {fact}'


@app.route('/comparar/<int:num1>/<int:num2>')
def comparar(num1, num2):
    if num1 > num2:
        return f'{num1} es mayor que {num2} y {num2} es menor que {num1}.'
    elif num1 < num2:
        return f'{num2} es mayor que {num1} y {num1} es menor que {num2}.'
    else:
        return f'{num1} y {num2} son iguales.'

if __name__ == '__main__':
    app.run(debug=True)