import sqlite3

# ==========================
# CONEXÃO COM O BANCO
# ==========================
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

# Criar tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER
)
""")

conexao.commit()


# ==========================
# CREATE
# ==========================
def cadastrar():
    nome = input("Nome: ")
    idade = int(input("Idade: "))

    cursor.execute(
        "INSERT INTO alunos (nome, idade) VALUES (?, ?)",
        (nome, idade)
    )

    conexao.commit()
    print("\n✅ Aluno cadastrado com sucesso!\n")


# ==========================
# READ
# ==========================
def listar():
    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    print("\n===== LISTA DE ALUNOS =====")

    if not alunos:
        print("Nenhum aluno cadastrado.\n")
        return

    for aluno in alunos:
        print(f"ID: {aluno[0]}")
        print(f"Nome: {aluno[1]}")
        print(f"Idade: {aluno[2]}")
        print("--------------------------")


# ==========================
# UPDATE
# ==========================
def atualizar():

    listar()

    id_aluno = int(input("\nDigite o ID do aluno: "))
    novo_nome = input("Novo nome: ")
    nova_idade = int(input("Nova idade: "))

    cursor.execute("""
    UPDATE alunos
    SET nome = ?, idade = ?
    WHERE id = ?
    """, (novo_nome, nova_idade, id_aluno))

    conexao.commit()

    print("\n✅ Aluno atualizado!\n")


# ==========================
# DELETE
# ==========================
def excluir():

    listar()

    id_aluno = int(input("\nDigite o ID que deseja excluir: "))

    cursor.execute(
        "DELETE FROM alunos WHERE id = ?",
        (id_aluno,)
    )

    conexao.commit()

    print("\n✅ Aluno removido!\n")


# ==========================
# MENU
# ==========================
while True:

    print("""
=========================
      CRUD DE ALUNOS
=========================

1 - Cadastrar
2 - Listar
3 - Atualizar
4 - Excluir
5 - Sair

=========================
""")
    opcao = input("Escolha uma opção: ").strip()

    print(repr(opcao))

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        atualizar()

    elif opcao == "4":
        excluir()

    elif opcao == "5":
        print("Encerrando o programa...")
        break

    else:
        print("\n Opção inválida!\n")

conexao.close()