from database import get_db_connection

class Leitor:
    @staticmethod
    def listar_todos():
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM leitores ORDER BY nome")
        leitores = cursor.fetchall()
        cursor.close()
        conn.close()
        return leitores

    @staticmethod
    def buscar_por_id(leitor_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM leitores WHERE id = %s", (leitor_id,))
        leitor = cursor.fetchone()
        cursor.close()
        conn.close()
        return leitor

    @staticmethod
    def criar(nome, email):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO leitores (nome, email) VALUES (%s, %s)", (nome, email))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def atualizar(leitor_id, nome, email):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE leitores SET nome = %s, email = %s WHERE id = %s", (nome, email, leitor_id))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def possui_emprestimos(leitor_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM emprestimos WHERE leitor_id = %s", (leitor_id,))
        total = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return total > 0

    @staticmethod
    def excluir(leitor_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM leitores WHERE id = %s", (leitor_id,))
        conn.commit()
        cursor.close()
        conn.close()
