from flask import render_template, request, redirect, url_for, flash, abort
from models import Autor
from controllers import autores_bp


@autores_bp.route("/")
def listar_autores():
    autores = Autor.listar_todos()
    return render_template("autores/lista.html", autores=autores)


@autores_bp.route("/novo", methods=["GET", "POST"])
def novo_autor():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        nacionalidade = request.form.get("nacionalidade", "").strip()

        if not nome:
            flash("Informe o nome do autor.", "erro")
            return render_template("autores/formulario.html", autor=None)

        Autor.criar(nome=nome, nacionalidade=nacionalidade or None)
        flash("Autor cadastrado com sucesso!", "sucesso")
        return redirect(url_for("autores.listar_autores"))

    return render_template("autores/formulario.html", autor=None)


@autores_bp.route("/<int:id>/editar", methods=["GET", "POST"])
def editar_autor(id):
    autor = Autor.buscar_por_id(id)
    if not autor:
        abort(404)

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()

        if not nome:
            flash("Informe o nome do autor.", "erro")
            return render_template("autores/formulario.html", autor=autor)

        nacionalidade = request.form.get("nacionalidade", "").strip() or None
        Autor.atualizar(id, nome, nacionalidade)

        flash("Autor atualizado com sucesso!", "sucesso")
        return redirect(url_for("autores.listar_autores"))

    return render_template("autores/formulario.html", autor=autor)


@autores_bp.route("/<int:id>/excluir", methods=["POST"])
def excluir_autor(id):
    autor = Autor.buscar_por_id(id)
    if not autor:
        abort(404)

    if Autor.possui_livros(id):
        flash("Não é possível excluir um autor que possui livros cadastrados.", "erro")
    else:
        Autor.excluir(id)
        flash("Autor excluído com sucesso!", "sucesso")

    return redirect(url_for("autores.listar_autores"))
