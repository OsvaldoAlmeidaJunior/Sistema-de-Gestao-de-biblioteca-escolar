from flask import Blueprint, jsonify, request

from servicos.emprestimo_servico import EmprestimoServico


emprestimo_bp = Blueprint(
    "emprestimos",
    __name__,
    url_prefix="/api/emprestimos"
)

servico = EmprestimoServico()


@emprestimo_bp.route("", methods=["GET"])
def listar_emprestimos():
    emprestimos = servico.listar()

    return jsonify([
        emprestimo.to_dict()
        for emprestimo in emprestimos
    ]), 200


@emprestimo_bp.route("/<int:emprestimo_id>", methods=["GET"])
def buscar_emprestimo(emprestimo_id):
    emprestimo = servico.buscar_por_id(emprestimo_id)

    return jsonify(emprestimo.to_dict()), 200


@emprestimo_bp.route("", methods=["POST"])
def cadastrar_emprestimo():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie um objeto JSON válido."
        }), 400

    emprestimo = servico.cadastrar(dados)

    return jsonify({
        "mensagem": "Empréstimo registrado com sucesso.",
        "emprestimo": emprestimo.to_dict()
    }), 201


@emprestimo_bp.route("/<int:emprestimo_id>", methods=["PUT"])
def atualizar_emprestimo(emprestimo_id):
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie um objeto JSON válido."
        }), 400

    emprestimo = servico.atualizar_status(
        emprestimo_id,
        dados
    )

    return jsonify({
        "mensagem": "Empréstimo atualizado com sucesso.",
        "emprestimo": emprestimo.to_dict()
    }), 200