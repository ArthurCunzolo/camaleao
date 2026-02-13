#Isso é um comentário em python

#Essa linha importa o Flask
from flask import Flask

#Cria a aplicação Flask
app = Flask(__name__)

#Define rota para a página inicial
@app.route("/")
def hello_world():
    #Retorna uma resposta HTML simples
    return "<p>Hello, World!</p>"

@app.route("/meunome")
def meu_nome():
    return "<h1>Me chame de:</h1><p>Arthur</p>"

#Faz a aplicação rodar - ULTIMA COISA
if __name__== "__main__":
    #Inicia o servidor
    app.run(debug=True)