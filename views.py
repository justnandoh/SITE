from main import app
from flask import render_template


#rotas
@app.route("/")
def homepage():
    return render_template('homepage.html')

@app.route('/contatos')
def contatos():
    return render_template('contatos.html')

@app.route('/usuarios/<nome_usuario>')
def usuario(nome_usuario):
    return render_template('usuarios.html', nome_usuario=nome_usuario)

@app.route("/login")
def login():
    return "logado com sucesso"