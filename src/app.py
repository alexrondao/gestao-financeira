from database import criar_tabelas
from financas import *
from importador_csv import importar_csv

def menu():

    while True:

        print("\n=== CONTROLE FINANCEIRO ===\n")

        print("1 - Importar extrato CSV")
        print("2 - Adicionar transação")
        print("3 - Deletar transação")
        print("4 - Mostrar saldo")
        print("5 - Relatório despesas")
        print("0 - Sair")

        op = input("\nEscolha: ")

        if op == "1":
            caminho = input("Caminho do CSV: ")
            importar_csv(caminho)

        elif op == "2":
            adicionar_transacao()

        elif op == "3":
            deletar_transacao()

        elif op == "4":
            mostrar_saldo()

        elif op == "5":
            relatorio_despesas()

        elif op == "0":
            break

criar_tabelas()
menu()