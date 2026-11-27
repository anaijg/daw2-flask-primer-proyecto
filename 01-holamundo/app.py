# importamos la clase Flask que está en el paquete flask
from flask import Flask

app = Flask(__name__) # creamos una instancia de Flask pasándole el módulo actual

#creamos las rutas
@app.route('/')
@app.route('/home')
def home(): 
    return ' <html><h1>ESTOY PROBANDO QUE ME CARGUE CÓDIGO HTML</h1></html>'

if __name__ == '__main__':
    app.run(debug=True)