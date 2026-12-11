from datetime import date
from database import get_db_connection

def popular_banco():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM autores")
    if cursor.fetchone()[0] > 0:
        print("O banco de dados já possui registros.")
        cursor.close()
        conn.close()
        return

    cursor.execute(
        "INSERT INTO autores (nome, nacionalidade) VALUES (%s, %s)",
        ("Machado de Assis", "Brasileira")
    )
    autor1_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO autores (nome, nacionalidade) VALUES (%s, %s)",
        ("Clarice Lispector", "Brasileira")
    )
    autor2_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO livros (titulo, genero, ano_publicacao, autor_id) VALUES (%s, %s, %s, %s)",
        ("Dom Casmurro", "Romance", 1899, autor1_id)
    )
    livro1_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO livros (titulo, genero, ano_publicacao, autor_id) VALUES (%s, %s, %s, %s)",
        ("A Hora da Estrela", "Romance", 1977, autor2_id)
    )
    livro2_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO leitores (nome, email) VALUES (%s, %s)",
        ("Ana Silva", "ana.silva@email.com")
    )
    leitor1_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO leitores (nome, email) VALUES (%s, %s)",
        ("Carlos Souza", "carlos.souza@email.com")
    )
    leitor2_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO emprestimos (leitor_id, livro_id, data_emprestimo, data_devolucao) VALUES (%s, %s, %s, %s)",
        (leitor1_id, livro1_id, date.today(), None)
    )

    conn.commit()
    cursor.close()
    conn.close()
    print("Dados iniciais cadastrados no MySQL com sucesso!")

if __name__ == "__main__":
    popular_banco()
