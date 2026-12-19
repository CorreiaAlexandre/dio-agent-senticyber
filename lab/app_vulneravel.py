# VERSÃO VULNERÁVEL a SQL Injection (a query é montada concatenando o que o usuário digita).
# A versão corrigida, com consulta parametrizada, está em lab/app.py.
"""
LABORATÓRIO DE SEGURANÇA - CÓDIGO PROPOSITALMENTE VULNERÁVEL
Este login é vulnerável a SQL Injection. Use só para estudo, na sua máquina.
Nunca use este padrão em produção.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'S3nhaF0rte!')")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('maria', 'maria123')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # VULNERÁVEL: a entrada do usuário é concatenada direto na query
    query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    print(f"[debug] Query executada: {query}")
    cur = conn.cursor()
    cur.execute(query)
    return cur.fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Login OK! Bem-vindo, {resultado[1]}.")
    else:
        print("Usuário ou senha inválidos.")
