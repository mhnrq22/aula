import unittest
import json
import os

from app import app, ARQUIVO_USUARIOS


class TestApp(unittest.TestCase):

    def setUp(self):
        # cria cliente de teste
        self.app = app.test_client()
        self.app.testing = True

        # garante um arquivo limpo antes de cada teste
        with open(ARQUIVO_USUARIOS, "w") as f:
            json.dump({}, f)

    # -------------------------
    # TESTE: carregar página login
    # -------------------------
    def test_home(self):
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Login", response.data)

    # -------------------------
    # TESTE: cadastro de usuário
    # -------------------------
    def test_cadastro_usuario(self):
        response = self.app.post("/registrar", data={
            "usuario": "teste",
            "senha": "12345678"
        })

        # deve redirecionar pro login
        self.assertEqual(response.status_code, 302)

        # verifica se salvou no JSON
        with open(ARQUIVO_USUARIOS, "r") as f:
            usuarios = json.load(f)

        self.assertIn("teste", usuarios)

    # -------------------------
    # TESTE: login correto
    # -------------------------
    def test_login_sucesso(self):

        # cria usuário antes
        with open(ARQUIVO_USUARIOS, "w") as f:
            json.dump({"teste": "12345678"}, f)

        response = self.app.post("/login", data={
            "usuario": "teste",
            "senha": "12345678"
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Bem-vindo", response.data)

    # -------------------------
    # TESTE: login errado
    # -------------------------
    def test_login_falha(self):

        response = self.app.post("/login", data={
            "usuario": "naoexiste",
            "senha": "12345678"
        })

        self.assertIn(b"incorretos", response.data)

    # -------------------------
    # TESTE: usuário duplicado
    # -------------------------
    def test_usuario_duplicado(self):

        with open(ARQUIVO_USUARIOS, "w") as f:
            json.dump({"teste": "12345678"}, f)

        response = self.app.post("/registrar", data={
            "usuario": "teste",
            "senha": "12345678"
        })

        self.assertIn(b"Usuario ja existe", response.data)

    # -------------------------
    # TESTE: validação senha inválida
    # -------------------------
    def test_senha_invalida(self):

        response = self.app.post("/registrar", data={
            "usuario": "teste",
            "senha": "123@@"   # inválido
        })

        self.assertIn(b"minimo 8 caracteres", response.data)


if __name__ == "__main__":
    unittest.main()
