from config.database import db
from entidades.usuario import Usuario
from repositorios.usuario_repositorio import UsuarioRepositorio
from servicos.excecoes import (
    DadosInvalidos,
    RecursoNaoEncontrado,
    Conflito
)


class UsuarioServico:

    def __init__(self):
        self.repositorio = UsuarioRepositorio()

    def listar(self):
        return self.repositorio.listar()

    def buscar_por_id(self, usuario_id):
        usuario = self.repositorio.buscar_por_id(usuario_id)

        if not usuario:
            raise RecursoNaoEncontrado("Usuário não encontrado.")

        return usuario

    def cadastrar(self, dados):
        nome = dados.get("nome")
        email = dados.get("email")

        if not nome or not isinstance(nome, str) or not nome.strip():
            raise DadosInvalidos("O nome é obrigatório.")

        if not email or not isinstance(email, str) or not email.strip():
            raise DadosInvalidos("O e-mail é obrigatório.")

        nome = nome.strip()
        email = email.strip().lower()

        if "@" not in email or "." not in email.split("@")[-1]:
            raise DadosInvalidos("Informe um e-mail válido.")

        if self.repositorio.buscar_por_email(email):
            raise Conflito("Já existe um usuário cadastrado com esse e-mail.")

        usuario = Usuario(
            nome=nome,
            email=email
        )

        self.repositorio.salvar(usuario)
        db.session.commit()

        return usuario

    def excluir(self, usuario_id):
        usuario = self.buscar_por_id(usuario_id)

        if usuario.emprestimos:
            raise Conflito(
                "Não é possível excluir um usuário que possui histórico de empréstimos."
            )

        self.repositorio.excluir(usuario)
        db.session.commit()

        return {"mensagem": "Usuário excluído com sucesso."}