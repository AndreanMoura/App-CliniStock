from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import User

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    # Se já estiver logado, envia para o estoque
    if current_user.is_authenticated:
        return redirect(url_for('estoque.pagina_estoque'))

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Login bem-sucedido!", "success")
            # ROTA CORRETA AQUI ⬇⬇⬇
            return redirect(url_for("estoque.pagina_estoque"))
        else:
            flash("Usuário ou senha incorretos.", "danger")

    return render_template("login.html")

@auth.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
