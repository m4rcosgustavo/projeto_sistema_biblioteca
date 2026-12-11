from database import get_db_connection

class Emprestimo:
    @staticmethod
    def listar_todos(livro_id=None, leitor_id=None):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT e.*, l.titulo AS livro_titulo, le.nome AS leitor_nome
            FROM emprestimos e
            JOIN livros l ON e.livro_id = l.id
            JOIN leitores le ON e.leitor_id = le.id
            WHERE 1=1
        """
        params = []
        if livro_id:
            query += " AND e.livro_id = %s"
            params.append(livro_id)
        if leitor_id:
            query += " AND e.leitor_id = %s"
            params.append(leitor_id)

        query += " ORDER BY e.data_emprestimo DESC"
        cursor.execute(query, params)
        emprestimos = cursor.fetchall()
        cursor.close()
        conn.close()
        return emprestimos

    @staticmethod
    def buscar_por_id(emprestimo_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM emprestimos WHERE id = %s", (emprestimo_id,))
        emprestimo = cursor.fetchone()
        cursor.close()
        conn.close()
        return emprestimo

    @staticmethod
    def livro_esta_emprestado(livro_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id FROM emprestimos WHERE livro_id = %s AND data_devolucao IS NULL",
            (livro_id,)
        )
        pendente = cursor.fetchone()
        cursor.close()
        conn.close()
        return pendente is not None

    @staticmethod
    def criar(leitor_id, livro_id, data_emprestimo):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO emprestimos (leitor_id, livro_id, data_emprestimo) VALUES (%s, %s, %s)",
            (leitor_id, livro_id, data_emprestimo)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def registrar_devolucao(emprestimo_id, data_devolucao):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE emprestimos SET data_devolucao = %s WHERE id = %s",
            (data_devolucao, emprestimo_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def excluir(emprestimo_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM emprestimos WHERE id = %s", (emprestimo_id,))
        conn.commit()
        cursor.close()
        conn.close()
