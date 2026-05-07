import sqlite3
from banco import conectar_banco
from menu import *

conexao, cursor = conectar_banco()

def cadastrar_usuario():
    try:
        nome = input("Nome: ").strip()
        idade = int(input("Idade: "))
        email = input("Email: ").strip()
        telefone = input("Telefone: ").strip()

        cursor.execute("""
        INSERT INTO usuarios(nome, idade, email, telefone)
        VALUES (?, ?, ?, ?)
        """, (nome, idade, email, telefone))
        conexao.commit()
        
        print("✅ Usuário cadastrado com sucesso!")

    except ValueError:
        print("❌ Idade inválida.")
    except sqlite3.Error as erro:
        print(f"❌ Erro no banco: {erro}")


def listar_usuarios():
    print("\nUSUÁRIOS EM ORDEM ALFABÉTICA".center(50, "-"))
    try:
        cursor.execute("""
        SELECT id, nome, idade, email, telefone
        FROM usuarios
        ORDER BY nome ASC
        """)
        usuarios = cursor.fetchall()

        if not usuarios:
            print("Nenhum usuário cadastrado.")

        else:
            for usuario in usuarios:
                id_usuario, nome, idade, email, telefone = usuario
                print(f"""
                ID: {id_usuario}
                Nome: {nome}
                Idade: {idade}
                Email: {email}
                Telefone: {telefone}
                {'-' * 40}
                """)

    except sqlite3.Error as erro:
        print(f"❌ Erro: {erro}")


def listar_menores():
    cursor.execute("""
    SELECT nome, idade, email, telefone
    FROM usuarios
    WHERE idade < 18
    ORDER BY nome ASC
    """)
    usuarios = cursor.fetchall()

    if not usuarios:
        print("Nenhum menor de idade cadastrado.")
    else:
        print("\nMENORES DE IDADE\n")
        for usuario in usuarios:
            nome, idade, email, telefone = usuario
            print(f"""
                Nome: {nome}
                Idade: {idade}
                Email: {email}
                Telefone: {telefone}
                {'-' * 30}
                """)


def listar_maiores():
    cursor.execute("""
    SELECT nome, idade, email, telefone
    FROM usuarios
    WHERE idade >= 18
    ORDER BY nome ASC
    """)
    usuarios = cursor.fetchall()

    if not usuarios:
        print("Nenhum maior de idade cadastrado.")
    else:
        print("\nMAIORES DE IDADE\n")
        for usuario in usuarios:
            nome, idade, email, telefone = usuario
            print(f"""
                Nome: {nome}
                Idade: {idade}
                Email: {email}
                Telefone: {telefone}
                {'-' * 30}
                """)


def editar_usuario():
    try:
        id_usuario = int(input("Digite o ID do usuário: "))

        cursor.execute("""
        SELECT * FROM usuarios
        WHERE id = ?
        """, (id_usuario,))
        usuario = cursor.fetchone()

        if not usuario:
            print("❌ Usuário não encontrado.")
            return
        print("""
            [1] Nome
            [2] Idade
            [3] Email
            [4] Telefone
            """)

        escolha = int(input("Escolha o campo: "))

        if escolha == 1:
            novo_nome = input("Novo nome: ")
            cursor.execute("""
            UPDATE usuarios
            SET nome = ?
            WHERE id = ?
            """, (novo_nome, id_usuario))

        elif escolha == 2:
            nova_idade = int(input("Nova idade: "))
            cursor.execute("""
            UPDATE usuarios
            SET idade = ?
            WHERE id = ?
            """, (nova_idade, id_usuario))

        elif escolha == 3:
            novo_email = input("Novo email: ")
            cursor.execute("""
            UPDATE usuarios
            SET email = ?
            WHERE id = ?
            """, (novo_email, id_usuario))

        elif escolha == 4:
            novo_tel = input("Novo telefone: ")
            cursor.execute("""
            UPDATE usuarios
            SET telefone = ?
            WHERE id = ?
            """, (novo_tel, id_usuario))

        else:
            print("❌ Opção inválida.")
            return
        conexao.commit()
        print("✅ Usuário atualizado!")

    except ValueError:
        print("❌ Entrada inválida.")


def remover_usuario():
    id_usuario = input("Digite o ID do usuário: ")
    cursor.execute("""
    SELECT * FROM usuarios
    WHERE id = ?
    """, (id_usuario,))
    usuario = cursor.fetchone()

    if usuario:
        cursor.execute("""
        DELETE FROM usuarios
        WHERE id = ?
        """, (id_usuario,))

        conexao.commit()
        print("🗑️ Usuário removido!")
    else:
        print("❌ Usuário não encontrado.")
