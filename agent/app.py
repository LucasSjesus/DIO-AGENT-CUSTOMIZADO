import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
SALT_FICTICIO = bytes.fromhex("a3" * 16)


def gerar_credenciais(senha):
    """Gera (salt, hash) para gravar na tabela usuarios."""
    if not isinstance(senha, str):
        raise ValueError("A senha deve ser texto.")

    salt = secrets.token_bytes(16)
    senha_hash = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return salt.hex(), senha_hash.hex()


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    try:
        with closing(sqlite3.connect(DB_PATH)) as conexao:
            cursor = conexao.execute(
                "SELECT salt, password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            credenciais = cursor.fetchone()
    except sqlite3.Error:
        return "Acesso Negado."

    if credenciais is None:
        salt = SALT_FICTICIO
        hash_armazenado = bytes(32)
    else:
        try:
            salt = bytes.fromhex(credenciais[0])
            hash_armazenado = bytes.fromhex(credenciais[1])
        except (TypeError, ValueError):
            return "Acesso Negado."

    hash_informado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )

    if hmac.compare_digest(hash_informado, hash_armazenado):
        return "Acesso Permitido!"
    return "Acesso Negado."
