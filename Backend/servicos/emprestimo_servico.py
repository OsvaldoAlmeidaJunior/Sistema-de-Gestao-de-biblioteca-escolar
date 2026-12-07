from datetime import date, datetime, timezone

from config.database import db
from entidades.emprestimo import Emprestimo
from repositorios.livro_repositorio import LivroRepositorio
from repositorios.usuario_repositorio import UsuarioRepositorio
from repositorios.emprestimo_repositorio import EmprestimoRepositorio

from servicos.excecoes import (
    DadosInvalidos,
    RecursoNaoEncontrado,
    Conflito
)


class EmprestimoServico:

    def __init__(self):
        self.livro_repositorio = LivroRepositorio()
        self.usuario_repositorio = UsuarioRepositorio()
        self.emprestimo_repositorio = EmprestimoRepositorio()

    def _atualizar_atraso(self, emprestimo):
        if (
            emprestimo.status == "emprestado"
            and emprestimo.data_prevista_devolucao < date.today()
        ):
            emprestimo.status = "atrasado"

    def listar(self):
        emprestimos = self.emprestimo_repositorio.listar()

        for emprestimo in emprestimos:
            self._atualizar_atraso(emprestimo)

        db.session.commit()

        return emprestimos

    def buscar_por_id(self, emprestimo_id):
        emprestimo = self.emprestimo_repositorio.buscar_por_id(
            emprestimo_id
        )

        if not emprestimo:
            raise RecursoNaoEncontrado("Empréstimo não encontrado.")

        self._atualizar_atraso(emprestimo)
        db.session.commit()

        return emprestimo

    def cadastrar(self, dados):
        livro_id = dados.get("livro_id")
        usuario_id = dados.get("usuario_id")
        data_prevista = dados.get("data_prevista_devolucao")

        if not isinstance(livro_id, int) or isinstance(livro_id, bool):
            raise DadosInvalidos("Informe um livro_id válido.")

        if not isinstance(usuario_id, int) or isinstance(usuario_id, bool):
            raise DadosInvalidos("Informe um usuario_id válido.")

        if not data_prevista:
            raise DadosInvalidos(
                "A data prevista para devolução é obrigatória."
            )

        try:
            data_prevista = date.fromisoformat(data_prevista)
        except (TypeError, ValueError):
            raise DadosInvalidos(
                "A data prevista deve estar no formato AAAA-MM-DD."
            )

        if data_prevista <= date.today():
            raise DadosInvalidos(
                "A data prevista de devolução deve ser futura."
            )

        try:
            # Bloqueia a linha do livro durante a operação.
            livro = self.livro_repositorio.buscar_por_id_com_bloqueio(
                livro_id
            )

            if not livro:
                raise RecursoNaoEncontrado("Livro não encontrado.")

            usuario = self.usuario_repositorio.buscar_por_id(usuario_id)

            if not usuario:
                raise RecursoNaoEncontrado("Usuário não encontrado.")

            if livro.quantidade_disponivel <= 0:
                raise Conflito("Não existem exemplares disponíveis desse livro.")

            emprestimo = Emprestimo(
                livro_id=livro.id,
                usuario_id=usuario.id,
                data_prevista_devolucao=data_prevista,
                status="emprestado"
            )

            livro.quantidade_disponivel -= 1

            self.emprestimo_repositorio.salvar(emprestimo)

            db.session.commit()

            return emprestimo

        except Exception:
            db.session.rollback()
            raise

    def atualizar_status(self, emprestimo_id, dados):
        novo_status = dados.get("status")

        if novo_status not in ["devolvido", "atrasado"]:
            raise DadosInvalidos(
                "O status deve ser 'devolvido' ou 'atrasado'."
            )

        try:
            emprestimo = (
                self.emprestimo_repositorio
                .buscar_por_id_com_bloqueio(emprestimo_id)
            )

            if not emprestimo:
                raise RecursoNaoEncontrado(
                    "Empréstimo não encontrado."
                )

            livro = self.livro_repositorio.buscar_por_id_com_bloqueio(
                emprestimo.livro_id
            )

            if not livro:
                raise RecursoNaoEncontrado("Livro relacionado não encontrado.")

            self._atualizar_atraso(emprestimo)

            if emprestimo.status == "devolvido":
                raise Conflito("Esse empréstimo já foi devolvido.")

            if novo_status == "atrasado":
                if emprestimo.data_prevista_devolucao >= date.today():
                    raise DadosInvalidos(
                        "O empréstimo ainda não está atrasado."
                    )

                emprestimo.status = "atrasado"

            elif novo_status == "devolvido":
                emprestimo.status = "devolvido"
                emprestimo.data_devolucao = datetime.now(timezone.utc)

                # A quantidade só aumenta quando ocorre a devolução.
                livro.quantidade_disponivel += 1

            db.session.commit()

            return emprestimo

        except Exception:
            db.session.rollback()
            raise