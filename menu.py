import sqlite3
from banco import conectar_banco
from crud import *

conexao, cursor = conectar_banco()


def menu():
    while True:
        print("\n" + " CADASTRO DE USUÁRIOS ".center(50, "-"))

        print("""
        [1] ADICIONAR USUÁRIO
        [2] LISTAR USUÁRIOS
        [3] LISTAR MENORES DE IDADE
        [4] LISTAR MAIORES DE IDADE
        [5] EDITAR USUÁRIO
        [6] REMOVER USUÁRIO
        [0] Sair
        """)

        try:
            opc = int(input("Escolha: "))

            if opc == 1:
                cadastrar_usuario()

            elif opc == 2:
                listar_usuarios()

            elif opc == 3:
                listar_menores()

            elif opc == 4:
                listar_maiores()

            elif opc == 5:
                editar_usuario()

            elif opc == 6:
                remover_usuario()

            elif opc == 0:
                print("Encerrando sistema...")
                break

            else:
                print("❌ Opção inválida.")

        except ValueError:
            print("❌ Digite apenas números.")

