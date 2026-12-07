from flask import Blueprint, jsonify, request

from servicos.usuario_servico import UsuarioServico


usuario_bp = Blueprint("usuarios", __name__, url_prefix="/api/usuarios")

servico = UsuarioServico()


@usuario_bp.route("", methods=["GET"])
def listar_usuarios():
    usuarios = servico.listar()

    return jsonify([
        usuario.to_dict() for usuario in usuarios
    ]), 200


@usuario_bp.route("/<int:usuario_id>", methods=["GET"])
def buscar_usuario(usuario_id):
    usuario = servico.buscar_por_id(usuario_id)

    return jsonify(usuario.to_dict()), 200


@usuario_bp.route("", methods=["POST"])
def cadastrar_usuario():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie um objeto JSON válido."
        }), 400

    usuario = servico.cadastrar(dados)

    return jsonify({
        "mensagem": "Usuário cadastrado com sucesso.",
        "usuario": usuario.to_dict()
    }), 201


@usuario_bp.route("/<int:usuario_id>", methods=["DELETE"])
def excluir_usuario(usuario_id):
    resultado = servico.excluir(usuario_id)

    return jsonify(resultado), 200