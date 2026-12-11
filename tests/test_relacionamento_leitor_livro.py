from datetime import date
from models import Autor, Livro, Leitor, Emprestimo
from database import get_db_connection

def test_leitor_pode_ter_varios_livros_e_livro_pode_ter_varios_leitores():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM emprestimos")
    cursor.execute("DELETE FROM livros")
    cursor.execute("DELETE FROM autores")
    cursor.execute("DELETE FROM leitores")
    conn.commit()
    cursor.close()
    conn.close()

    Autor.criar("Autor Teste", "Brasileira")
    autor = Autor.listar_todos()[0]

    Livro.criar("Livro A", "Romance", 2019, autor["id"])
    Livro.criar("Livro B", "Aventura", 2022, autor["id"])
    livros = Livro.listar_todos()

    Leitor.criar("Leitor 1", "leitor1@teste.com")
    Leitor.criar("Leitor 2", "leitor2@teste.com")
    leitores = Leitor.listar_todos()

    Emprestimo.criar(leitores[0]["id"], livros[0]["id"], date.today())
    emp1 = Emprestimo.listar_todos()[0]
    Emprestimo.registrar_devolucao(emp1["id"], date.today())

    Emprestimo.criar(leitores[0]["id"], livros[1]["id"], date.today())
    Emprestimo.criar(leitores[1]["id"], livros[0]["id"], date.today())

    todos = Emprestimo.listar_todos()
    assert len(todos) == 3
