Trabalho de Banco de Dados - CRUD com MongoDB (Docker)

Aluno: Alexander Nunes Guido  
Matrícula: 202322123  
Disciplina: Banco de Dados  

Implementar um CRUD (Create, Read, Update, Delete) em MongoDB, simulando o cadastro de uma biblioteca.
Cada livro possui os seguintes campos: "titulo", "autor", "genero", "isbn".

Executando o PowerShell:
docker-compose up --build

Isso irá:
- Criar e subir um container com MongoDB 6.0
- Criar e subir um container com a aplicação Python (pymongo)
- Rodar o "app.py" em modo demonstração ("--demo")

Ver os logs da aplicação
docker-compose logs -f app

Você verá as operações de CRUD sendo executadas (CREATE, READ, UPDATE, DELETE).

Estrutura do Projeto:

- app/app.py → código CRUD (pymongo)
- app/db.py → conexão com MongoDB
- requirements.txt → dependências
- docker-compose.yml → sobe MongoDB + app
- Dockerfile → build da aplicação em container
- create_remote.ps1 → script para configurar git e dar push no GitHub


A saída ficará assim:

>>> Criando livros...
Livro inserido com id: 64f
Livro inserido com id: 64f

>>> Listando livros:
{'_id': ObjectId('64f...'), 'titulo': 'Dom Casmurro', 'autor': 'Machado de Assis', 'genero': 'Romance', 'isbn': '1234567890'}
{'_id': ObjectId('64f...'), 'titulo': 'O Alienista', 'autor': 'Machado de Assis', 'genero': 'Novela', 'isbn': '0987654321'}

>>> Atualizando gênero do livro
Livro atualizado com sucesso!

>>> Deletando livro
Livro deletado com sucesso!
