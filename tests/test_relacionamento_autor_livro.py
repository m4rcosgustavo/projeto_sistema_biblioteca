from models import Autor, Livro
from database import get_db_connection

def test_autor_pode_ter_varios_livros():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM emprestimos")
    cursor.execute("DELETE FROM livros")
    cursor.execute("DELETE FROM autores")
    conn.commit()
    cursor.close()
    conn.close()

    Autor.criar("Autor Teste", "Brasileira")
    autor = Autor.listar_todos()[0]

    Livro.criar("Livro 1", "Ficção", 2020, autor["id"])
    Livro.criar("Livro 2", "Drama", 2021, autor["id"])

    livros = Livro.listar_todos()
    livros_do_autor = [l for l in livros if l["autor_id"] == autor["id"]]

    assert len(livros_do_autor) == 2
