from flask import Flask
from config.database import db
from routes.product_routes import product_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ecommerce.db"
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "Hello, Flask MVC!"

# Registrando o Blueprint (rotas)
app.register_blueprint(product_bp)

if __name__ == "__main__":
    app.run(debug=True)
