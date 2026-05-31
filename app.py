from flask import Flask
app = Flask(__name__)

@app.route('/')
def hola_mundo():
    return '¡Hola Mundo desde Python y Flask en Docker!'

if __name__ == '__main__':
    # Tu PDF enfatiza la importancia de escuchar en 0.0.0.0
    app.run(host='0.0.0.0', port=5000)