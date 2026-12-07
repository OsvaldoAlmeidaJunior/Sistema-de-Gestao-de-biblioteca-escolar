import os

from flask import Flask, jsonify
from dotenv import load_dotenv
from sqlalchemy.exc import IntegrityError

from config.database import db, migrate

# Importação das entidades para o Flask-Migrate reconhecê-las.
from entidades.livro import Livro
from entidades.usuario import Usuario
from entidades.emprestimo import Emprestimo

# Importação das rotas.
from recursos.livro_recurso import livro_bp
from recursos.usuario_recurso import usuario_bp
from recursos.emprestimo_recurso import emprestimo_bp

# Importação das exceções.
from servicos.excecoes import (
    ErroNegocio,
    RecursoNaoEncontrado,
    Conflito,
    DadosInvalidos
)


load_dotenv(override=True)

app = Flask(__name__)

# Configuração do banco PostgreSQL.
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False



if not app.config["SQLALCHEMY_DATABASE_URI"]:
    raise RuntimeError(
        "DATABASE_URL não foi configurada no arquivo .env."
    )

# Inicialização do banco e das migrações.
db.init_app(app)
migrate.init_app(app, db)


# Registro das rotas.
app.register_blueprint(livro_bp)
app.register_blueprint(usuario_bp)
app.register_blueprint(emprestimo_bp)


# Rota inicial para verificar se a API está funcionando.
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "API da Biblioteca funcionando!",
        "status": "online"
    }), 200


# Tratamento de erros de negócio.
@app.errorhandler(RecursoNaoEncontrado)
def tratar_nao_encontrado(erro):
    db.session.rollback()

    return jsonify({
        "erro": str(erro)
    }), 404


@app.errorhandler(Conflito)
def tratar_conflito(erro):
    db.session.rollback()

    return jsonify({
        "erro": str(erro)
    }), 409


@app.errorhandler(DadosInvalidos)
def tratar_dados_invalidos(erro):
    db.session.rollback()

    return jsonify({
        "erro": str(erro)
    }), 400


@app.errorhandler(ErroNegocio)
def tratar_erro_negocio(erro):
    db.session.rollback()

    return jsonify({
        "erro": str(erro)
    }), 400


@app.errorhandler(IntegrityError)
def tratar_integridade(erro):
    db.session.rollback()

    return jsonify({
        "erro": "Não foi possível concluir a operação devido a uma restrição do banco de dados."
    }), 409


@app.errorhandler(404)
def tratar_rota_nao_encontrada(erro):
    return jsonify({
        "erro": "Rota não encontrada."
    }), 404


@app.errorhandler(405)
def tratar_metodo_nao_permitido(erro):
    return jsonify({
        "erro": "Método HTTP não permitido para esta rota."
    }), 405


if __name__ == "__main__":
    app.run(debug=True)