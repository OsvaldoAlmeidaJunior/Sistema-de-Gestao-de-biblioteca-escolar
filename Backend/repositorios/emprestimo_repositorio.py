from config.database import db
from entidades.emprestimo import Emprestimo


class EmprestimoRepositorio:

    def listar(self):
        return Emprestimo.query.order_by(Emprestimo.id).all()

    def buscar_por_id(self, emprestimo_id):
        return db.session.get(Emprestimo, emprestimo_id)

    def buscar_por_id_com_bloqueio(self, emprestimo_id):
        return (
            Emprestimo.query
            .filter_by(id=emprestimo_id)
            .with_for_update()
            .first()
        )

    def listar_por_livro(self, livro_id):
        return Emprestimo.query.filter_by(
            livro_id=livro_id
        ).all()

    def listar_ativos_por_livro(self, livro_id):
        return Emprestimo.query.filter(
            Emprestimo.livro_id == livro_id,
            Emprestimo.status.in_(["emprestado", "atrasado"])
        ).all()

    def salvar(self, emprestimo):
        db.session.add(emprestimo)
        db.session.flush()
        return emprestimo