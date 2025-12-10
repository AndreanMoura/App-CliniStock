from flask import Flask
from flask_login import LoginManager
from config import Config
from models import db, User
from routes.auth import auth
from routes.estoque import estoque

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # banco
    db.init_app(app)

    # login
    login = LoginManager()
    login.login_view = "auth.login"
    login.init_app(app)

    @login.user_loader
    def load_user(id):
        return User.query.get(int(id))

    # Rotas
    app.register_blueprint(auth)
    app.register_blueprint(estoque)

    return app

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # cria admin se não existir
        if not User.query.filter_by(username="admin").first():
            admin = User(username="admin")
            admin.set_password("123456")
            db.session.add(admin)
            db.session.commit()
            print("Admin criado: admin / 123456")

    app.run(debug=True)
