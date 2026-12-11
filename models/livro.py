from database import get_db_connection

class Livro:
    @staticmethod
    def listar_todos():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT l.*, a.nome AS autor_nome 
            FROM livros l
            JOIN autores a ON l.autor_id = a.id
            ORDER BY l.titulo
        """
        cursor.execute(query)
        livros = cursor.fetchall()
        cursor.close()
        conn.close()
        return livros

    @staticmethod
    def buscar_por_id(livro_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM livros WHERE id = %s", (livro_id,))
        livro = cursor.fetchone()
        cursor.close()
        conn.close()
        return livro

    @staticmethod
    def criar(titulo, genero, ano_publicacao, autor_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO livros (titulo, genero, ano_publicacao, autor_id) VALUES (%s, %s, %s, %s)",
            (titulo, genero, ano_publicacao, autor_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def atualizar(livro_id, titulo, genero, ano_publicacao, autor_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            """UPDATE livros 
               SET titulo = %s, genero = %s, ano_publicacao = %s, autor_id = %s 
               WHERE id = %s""",
            (titulo, genero, ano_publicacao, autor_id, livro_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def possui_emprestimos(livro_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM emprestimos WHERE livro_id = %s", (livro_id,))
        total = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return total > 0

    @staticmethod
    def excluir(livro_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM livros WHERE id = %s", (livro_id,))
        conn.commit()
        cursor.close()
        conn.close()
