from flask import render_template, request, redirect, url_for, flash, abort
from mysql.connector import IntegrityError
from controllers import leitores_bp
from models import Leitor


@leitores_bp.route("/")
def listar_leitores():
    leitores = Leitor.listar_todos()
    return render_template("leitores/lista.html", leitores=leitores)


@leitores_bp.route("/novo", methods=["GET", "POST"])
def novo_leitor():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()

        if not nome or not email:
            flash("Preencha nome e e-mail.", "erro")
            return render_template("leitores/formulario.html", leitor=None)

        try:
            Leitor.criar(nome=nome, email=email)
        except IntegrityError:
            flash("Este e-mail já está cadastrado.", "erro")
            return render_template("leitores/formulario.html", leitor=None)

        flash("Leitor cadastrado com sucesso!", "sucesso")
        return redirect(url_for("leitores.listar_leitores"))

    return render_template("leitores/formulario.html", leitor=None)


@leitores_bp.route("/<int:id>/editar", methods=["GET", "POST"])
def editar_leitor(id):
    leitor = Leitor.buscar_por_id(id)
    if not leitor:
        abort(404)

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()

        if not nome or not email:
            flash("Preencha nome e e-mail.", "erro")
            return render_template("leitores/formulario.html", leitor=leitor)

        try:
            Leitor.atualizar(id, nome, email)
        except IntegrityError:
            flash("Este e-mail já está cadastrado por outro leitor.", "erro")
            return render_template("leitores/formulario.html", leitor=leitor)

        flash("Leitor atualizado com sucesso!", "sucesso")
        return redirect(url_for("leitores.listar_leitores"))

    return render_template("leitores/formulario.html", leitor=leitor)


@leitores_bp.route("/<int:id>/excluir", methods=["POST"])
def excluir_leitor(id):
    leitor = Leitor.buscar_por_id(id)
    if not leitor:
        abort(404)

    if Leitor.possui_emprestimos(id):
        flash("Não é possível excluir um leitor que possui empréstimos registrados.", "erro")
    else:
        Leitor.excluir(id)
        flash("Leitor excluído com sucesso!", "sucesso")

    return redirect(url_for("leitores.listar_leitores"))
