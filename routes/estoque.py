from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models import Produto, db

# Blueprint
estoque = Blueprint("estoque", __name__)

# -----------------------------
# Página principal do estoque
# -----------------------------
@estoque.route("/")
@login_required
def pagina_estoque():
    produtos = Produto.query.order_by(Produto.nome).all()
    return render_template("estoque.html", produtos=produtos)

# -----------------------------
# Adicionar produto
# -----------------------------
@estoque.route("/adicionar", methods=['POST'])
@login_required
def adicionar():
    nome = request.form.get("nome")
    quantidade = request.form.get("quantidade")

    if not nome or not quantidade.isdigit():
        flash("Preencha os campos corretamente.", "danger")
        return redirect(url_for("estoque.pagina_estoque"))

    novo = Produto(nome=nome, quantidade=int(quantidade))
    db.session.add(novo)
    db.session.commit()

    flash("Produto adicionado com sucesso!", "success")
    return redirect(url_for("estoque.pagina_estoque"))

# -----------------------------
# Excluir produto
# -----------------------------
@estoque.route("/excluir/<int:id>", methods=['POST'])
@login_required
def excluir(id):
    produto = Produto.query.get_or_404(id)
    db.session.delete(produto)
    db.session.commit()

    flash("Produto excluído.", "warning")
    return redirect(url_for("estoque.pagina_estoque"))
