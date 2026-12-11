from flask import render_template, request, redirect, url_for, flash, abort
from controllers import livros_bp
from models import Livro, Autor


@livros_bp.route("/")
def listar_livros():
    livros = Livro.listar_todos()
    return render_template("livros/lista.html", livros=livros)


@livros_bp.route("/novo", methods=["GET", "POST"])
def novo_livro():
    autores = Autor.listar_todos()

    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        genero = request.form.get("genero", "").strip() or None
        ano_publicacao = request.form.get("ano_publicacao", type=int)
        autor_id = request.form.get("autor_id", type=int)

        if not titulo or not autor_id:
            flash("Informe o título e selecione um autor.", "erro")
            return render_template("livros/formulario.html", livro=None, autores=autores)

        Livro.criar(titulo, genero, ano_publicacao, autor_id)
        flash("Livro cadastrado com sucesso!", "sucesso")
        return redirect(url_for("livros.listar_livros"))

    return render_template("livros/formulario.html", livro=None, autores=autores)


@livros_bp.route("/<int:id>/editar", methods=["GET", "POST"])
def editar_livro(id):
    livro = Livro.buscar_por_id(id)
    if not livro:
        abort(404)

    autores = Autor.listar_todos()

    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        genero = request.form.get("genero", "").strip() or None
        ano_publicacao = request.form.get("ano_publicacao", type=int)
        autor_id = request.form.get("autor_id", type=int)

        if not titulo or not autor_id:
            flash("Informe o título e selecione um autor.", "erro")
            return render_template("livros/formulario.html", livro=livro, autores=autores)

        Livro.atualizar(id, titulo, genero, ano_publicacao, autor_id)
        flash("Livro atualizado com sucesso!", "sucesso")
        return redirect(url_for("livros.listar_livros"))

    return render_template("livros/formulario.html", livro=livro, autores=autores)


@livros_bp.route("/<int:id>/excluir", methods=["POST"])
def excluir_livro(id):
    livro = Livro.buscar_por_id(id)
    if not livro:
        abort(404)

    if Livro.possui_emprestimos(id):
        flash("Não é possível excluir um livro que possui empréstimos registrados.", "erro")
    else:
        Livro.excluir(id)
        flash("Livro excluído com sucesso!", "sucesso")

    return redirect(url_for("livros.listar_livros"))
