from flask import Blueprint, jsonify, request

from servicos.livro_servico import LivroServico


livro_bp = Blueprint("livros", __name__, url_prefix="/api/livros")

servico = LivroServico()


@livro_bp.route("", methods=["GET"])
def listar_livros():
    livros = servico.listar()

    return jsonify([
        livro.to_dict() for livro in livros
    ]), 200


@livro_bp.route("/<int:livro_id>", methods=["GET"])
def buscar_livro(livro_id):
    livro = servico.detalhar(livro_id)

    return jsonify(livro), 200


@livro_bp.route("", methods=["POST"])
def cadastrar_livro():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie um objeto JSON válido."
        }), 400

    livro = servico.cadastrar(dados)

    return jsonify({
        "mensagem": "Livro cadastrado com sucesso.",
        "livro": livro.to_dict()
    }), 201


@livro_bp.route("/<int:livro_id>", methods=["DELETE"])
def excluir_livro(livro_id):
    resultado = servico.excluir(livro_id)

    return jsonify(resultado), 200