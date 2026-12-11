from datetime import date
from flask import render_template, request, redirect, url_for, flash, abort
from controllers import emprestimos_bp
from models import Livro, Leitor, Emprestimo


@emprestimos_bp.route("/")
def listar_emprestimos():
    livro_id = request.args.get("livro_id", type=int)
    leitor_id = request.args.get("leitor_id", type=int)

    emprestimos = Emprestimo.listar_todos(livro_id=livro_id, leitor_id=leitor_id)
    livros = Livro.listar_todos()
    leitores = Leitor.listar_todos()

    return render_template(
        "emprestimos/lista.html",
        emprestimos=emprestimos,
        livros=livros,
        leitores=leitores,
        livro_id=livro_id,
        leitor_id=leitor_id
    )


@emprestimos_bp.route("/novo", methods=["GET", "POST"])
def novo_emprestimo():
    livros = Livro.listar_todos()
    leitores = Leitor.listar_todos()

    if request.method == "POST":
        livro_id = request.form.get("livro_id", type=int)
        leitor_id = request.form.get("leitor_id", type=int)

        livro = Livro.buscar_por_id(livro_id) if livro_id else None
        leitor = Leitor.buscar_por_id(leitor_id) if leitor_id else None

        if not livro or not leitor:
            flash("Selecione um livro e um leitor válidos.", "erro")
            return render_template(
                "emprestimos/formulario.html",
                livros=livros,
                leitores=leitores
            )

        if Emprestimo.livro_esta_emprestado(livro_id):
            flash("Este livro já possui um empréstimo pendente.", "erro")
            return render_template(
                "emprestimos/formulario.html",
                livros=livros,
                leitores=leitores
            )

        Emprestimo.criar(
            leitor_id=leitor_id,
            livro_id=livro_id,
            data_emprestimo=date.today()
        )

        flash("Empréstimo registrado com sucesso!", "sucesso")
        return redirect(url_for("emprestimos.listar_emprestimos"))

    return render_template(
        "emprestimos/formulario.html",
        livros=livros,
        leitores=leitores
    )


@emprestimos_bp.route("/<int:id>/devolver", methods=["POST"])
def devolver_emprestimo(id):
    emprestimo = Emprestimo.buscar_por_id(id)
    if not emprestimo:
        abort(404)

    if emprestimo["data_devolucao"]:
        flash("Este livro já foi devolvido.", "erro")
    else:
        Emprestimo.registrar_devolucao(id, date.today())
        flash("Livro devolvido com sucesso!", "sucesso")

    return redirect(url_for("emprestimos.listar_emprestimos"))


@emprestimos_bp.route("/<int:id>/excluir", methods=["POST"])
def excluir_emprestimo(id):
    emprestimo = Emprestimo.buscar_por_id(id)
    if not emprestimo:
        abort(404)

    Emprestimo.excluir(id)
    flash("Empréstimo excluído com sucesso!", "sucesso")
    return redirect(url_for("emprestimos.listar_emprestimos"))
