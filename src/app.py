import os
from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return '¡Hola, Comandante! 🚀 Flask está funcionando dentro de VS Code perfectamente.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
