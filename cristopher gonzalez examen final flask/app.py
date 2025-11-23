from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Página principal
@app.route('/')
def home():
    return render_template('index.html')

# Ejercicio 1 - Calculadora de Pinturas
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Obtener datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad_tarros = int(request.form['cantidad_tarros'])
        
        # Precios y cálculos
        precio_por_tarro = 9000
        total_sin_descuento = cantidad_tarros * precio_por_tarro
        
        # Calcular descuento según la edad
        if edad >= 18 and edad <= 30:
            descuento_porcentaje = 15
            descuento_monto = total_sin_descuento * 0.15
            total_con_descuento = total_sin_descuento - descuento_monto
        elif edad > 30:
            descuento_porcentaje = 25
            descuento_monto = total_sin_descuento * 0.25
            total_con_descuento = total_sin_descuento - descuento_monto
        else:  # edad < 18
            descuento_porcentaje = 0
            total_con_descuento = total_sin_descuento
        
        return render_template('ejercicio1.html', 
                             nombre=nombre,
                             edad=edad,
                             cantidad_tarros=cantidad_tarros,
                             total_sin_descuento=total_sin_descuento,
                             total_con_descuento=total_con_descuento,
                             descuento_porcentaje=descuento_porcentaje,
                             precio_por_tarro=precio_por_tarro)
    
    return render_template('ejercicio1.html')

# Ejercicio 2 - Sistema de Login
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        
        # Verificar credenciales
        if usuario == 'cristopher' and password == 'admin':
            mensaje = 'Bienvenido administrador cristopher'
            tipo = 'exito'
        elif usuario == 'felipe' and password == 'user':
            mensaje = 'Bienvenido usuario felipe'
            tipo = 'exito'
        else:
            mensaje = 'Usuario o contraseña incorrectos'
            tipo = 'error'
        
        return render_template('ejercicio2.html', mensaje=mensaje, tipo=tipo)
    
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)