from database import get_db_connection

class Autor:
    @staticmethod
    def listar_todos():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM autores ORDER BY nome")
        autores = cursor.fetchall()
        cursor.close()
        conn.close()
        return autores

    @staticmethod
    def buscar_por_id(autor_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM autores WHERE id = %s", (autor_id,))
        autor = cursor.fetchone()
        cursor.close()
        conn.close()
        return autor

    @staticmethod
    def criar(nome, nacionalidade):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO autores (nome, nacionalidade) VALUES (%s, %s)",
            (nome, nacionalidade)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def atualizar(autor_id, nome, nacionalidade):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE autores SET nome = %s, nacionalidade = %s WHERE id = %s",
            (nome, nacionalidade, autor_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def possui_livros(autor_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM livros WHERE autor_id = %s", (autor_id,))
        total = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return total > 0

    @staticmethod
    def excluir(autor_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM autores WHERE id = %s", (autor_id,))
        conn.commit()
        cursor.close()
        conn.close()
