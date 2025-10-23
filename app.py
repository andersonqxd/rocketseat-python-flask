#importando o Flask
from flask import Flask

app = Flask(__name__)

# Definindo a rota raiz (initial page)

@app.route('/')
def home():
    return "Hello, Flask!"

if __name__ == '__main__':
    app.run(debug=True)