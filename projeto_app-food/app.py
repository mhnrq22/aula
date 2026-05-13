from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

ARQUIVO_USUARIOS = "usuarios.json"


# =====================================
# CRIA O JSON AUTOMATICAMENTE
# =====================================

if not os.path.exists(ARQUIVO_USUARIOS):
    with open(ARQUIVO_USUARIOS, "w") as arquivo:
        json.dump({}, arquivo)


# =====================================
# FUNÇÕES AUXILIARES
# =====================================

def carregar_usuarios():

    with open(ARQUIVO_USUARIOS, "r") as arquivo:
        return json.load(arquivo)


def salvar_usuarios(usuarios):

    with open(ARQUIVO_USUARIOS, "w") as arquivo:
        json.dump(usuarios, arquivo, indent=4)


def usuario_valido(usuario):

    return usuario.isalnum()


def senha_valida(senha):

    return senha.isalnum() and len(senha) >= 8


# =====================================
# ROTAS
# =====================================

@app.route("/")
def home():

    return render_template("login.html")


@app.route("/cadastro")
def cadastro():

    return render_template("cadastro.html")


@app.route("/login", methods=["POST"])
def login():

    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    usuarios = carregar_usuarios()

    if usuario in usuarios and usuarios[usuario] == senha:

        return render_template(
            "dashboard.html",
            usuario=usuario
        )

    return """
    <h1>Usuário ou senha incorretos.</h1>
    <a href="/">Voltar</a>
    """


@app.route("/registrar", methods=["POST"])
def registrar():

    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    usuarios = carregar_usuarios()

    # valida usuário
    if not usuario_valido(usuario):

        return """
        <h1>Usuário deve conter apenas letras e números.</h1>
        <a href="/cadastro">Voltar</a>
        """

    # valida senha
    if not senha_valida(senha):

        return """
        <h1>A senha deve conter apenas letras e números
        e possuir no mínimo 8 caracteres.</h1>

        <a href="/cadastro">Voltar</a>
        """

    # usuário já existe
    if usuario in usuarios:

        return """
        <h1>Usuário já existe.</h1>
        <a href="/cadastro">Voltar</a>
        """

    # salva usuário
    usuarios[usuario] = senha

    salvar_usuarios(usuarios)

    return redirect(url_for("home"))


# =====================================
# INICIAR SERVIDOR
# =====================================

if __name__ == "__main__":
    app.run(debug=True)