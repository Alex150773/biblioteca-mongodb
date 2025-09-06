import argparse
from bson.objectid import ObjectId
from db import get_db

db = get_db()
colecao = db["livros"]

def create_livro(titulo, autor, genero, isbn):
    livro = {"titulo": titulo, "autor": autor, "genero": genero, "isbn": isbn}
    result = colecao.insert_one(livro)
    print(f"Livro inserido com id: {result.inserted_id}")

def read_livros():
    for livro in colecao.find():
        print(livro)

def update_livro(livro_id, novo_genero):
    result = colecao.update_one({"_id": ObjectId(livro_id)}, {"$set": {"genero": novo_genero}})
    if result.modified_count > 0:
        print("Livro atualizado com sucesso!")
    else:
        print("Nenhuma modificação realizada.")

def delete_livro(livro_id):
    result = colecao.delete_one({"_id": ObjectId(livro_id)})
    if result.deleted_count > 0:
        print("Livro deletado com sucesso!")
    else:
        print("Livro não encontrado.")

def demo():
    print(">>> Criando livros...")
    create_livro("Dom Casmurro", "Machado de Assis", "Romance", "1234567890")
    create_livro("O Alienista", "Machado de Assis", "Novela", "0987654321")
    print("\n>>> Listando livros:")
    read_livros()
    livro = colecao.find_one()
    if livro:
        print(f"\n>>> Atualizando gênero do livro {livro['_id']}...")
        update_livro(str(livro['_id']), "Clássico")
        print("\n>>> Livros após atualização:")
        read_livros()
        print(f"\n>>> Deletando livro {livro['_id']}...")
        delete_livro(str(livro['_id']))
        print("\n>>> Livros restantes:")
        read_livros()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true", help="Executa o modo demonstração.")
    args = parser.parse_args()

    if args.demo:
        demo()
    else:
        print("Use --demo para rodar a demonstração do CRUD.")
