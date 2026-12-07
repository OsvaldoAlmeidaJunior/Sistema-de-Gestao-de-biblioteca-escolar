from config.database import db
from entidades.livro import Livro
from repositorios.livro_repositorio import LivroRepositorio
from repositorios.emprestimo_repositorio import EmprestimoRepositorio
from servicos.excecoes import (
    DadosInvalidos,
    RecursoNaoEncontrado,
    Conflito
)


class LivroServico:

    def __init__(self):
        self.repositorio = LivroRepositorio()
        self.emprestimo_repositorio = EmprestimoRepositorio()

    def listar(self):
        return self.repositorio.listar()

    def buscar_por_id(self, livro_id):
        livro = self.repositorio.buscar_por_id(livro_id)

        if not livro:
            raise RecursoNaoEncontrado("Livro não encontrado.")

        return livro

    def cadastrar(self, dados):
        campos_obrigatorios = [
            "titulo",
            "autor",
            "codigo_isbn",
            "categoria",
            "quantidade_disponivel"
        ]

        for campo in campos_obrigatorios:
            if campo not in dados:
                raise DadosInvalidos(
                    f"O campo '{campo}' é obrigatório."
                )

        titulo = dados["titulo"].strip()
        autor = dados["autor"].strip()
        codigo_isbn = dados["codigo_isbn"].strip()
        categoria = dados["categoria"].strip()

        if not all([titulo, autor, codigo_isbn, categoria]):
            raise DadosInvalidos(
                "Os campos de texto não podem estar vazios."
            )

        quantidade = dados["quantidade_disponivel"]

        if isinstance(quantidade, bool) or not isinstance(quantidade, int):
            raise DadosInvalidos(
                "A quantidade disponível deve ser um número inteiro."
            )

        if quantidade < 0:
            raise DadosInvalidos(
                "A quantidade disponível não pode ser negativa."
            )

        if self.repositorio.buscar_por_isbn(codigo_isbn):
            raise Conflito("Já existe um livro cadastrado com esse ISBN.")

        livro = Livro(
            titulo=titulo,
            autor=autor,
            codigo_isbn=codigo_isbn,
            categoria=categoria,
            quantidade_disponivel=quantidade
        )

        self.repositorio.salvar(livro)
        db.session.commit()

        return livro

    def detalhar(self, livro_id):
        livro = self.buscar_por_id(livro_id)

        emprestimos = self.emprestimo_repositorio.listar_ativos_por_livro(
            livro_id
        )

        resultado = livro.to_dict()
        resultado["emprestimos_ativos"] = [
            emprestimo.to_dict()
            for emprestimo in emprestimos
        ]

        return resultado

    def excluir(self, livro_id):
        livro = self.buscar_por_id(livro_id)

        emprestimos = self.emprestimo_repositorio.listar_por_livro(
            livro_id
        )

        if emprestimos:
            raise Conflito(
                "Não é possível excluir um livro que possui histórico de empréstimos."
            )

        self.repositorio.excluir(livro)
        db.session.commit()

        return {"mensagem": "Livro excluído com sucesso."}