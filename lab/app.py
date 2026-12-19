# VERSÃO CORRIGIDA: protegida contra SQL Injection com consulta parametrizada.
# A versão vulnerável original, para comparação, está em lab/app_vulneravel.py.
"""
LABORATÓRIO DE SEGURANÇA - VERSÃO CORRIGIDA
Login protegido contra SQL Injection com consulta parametrizada.
As senhas são guardadas como hash (PBKDF2), nunca em texto puro.
"""
import hashlib
import hmac
import os
import sqlite3

ITERACOES = 600_000


def gerar_hash(senha, salt=None):
    salt = salt or os.urandom(16)
    hash_senha = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)
    return salt.hex() + ":" + hash_senha.hex()


def verificar_senha(senha, armazenado):
    salt_hex, hash_hex = armazenado.split(":")
    calculado = gerar_hash(senha, bytes.fromhex(salt_hex)).split(":")[1]
    # Comparação em tempo constante, para não vazar informação pelo tempo de resposta
    return hmac.compare_digest(calculado, hash_hex)


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha_hash TEXT)")
    usuarios = [("admin", "S3nhaF0rte!"), ("maria", "maria123")]
    for usuario, senha in usuarios:
        cur.execute(
            "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
            (usuario, gerar_hash(senha)),
        )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # SEGURO: a entrada vai como parâmetro (?), nunca concatenada no SQL
    cur = conn.cursor()
    cur.execute(
        "SELECT id, usuario, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    )
    linha = cur.fetchone()
    if linha and verificar_senha(senha, linha[2]):
        return linha
    return None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Login OK! Bem-vindo, {resultado[1]}.")
    else:
        print("Usuário ou senha inválidos.")
