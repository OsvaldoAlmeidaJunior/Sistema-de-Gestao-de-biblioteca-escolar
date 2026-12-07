from config.database import db
from entidades.livro import Livro


class LivroRepositorio:

    def listar(self):
        return Livro.query.order_by(Livro.id).all()

    def buscar_por_id(self, livro_id):
        return db.session.get(Livro, livro_id)

    def buscar_por_isbn(self, codigo_isbn):
        return Livro.query.filter_by(
            codigo_isbn=codigo_isbn
        ).first()

    def buscar_por_id_com_bloqueio(self, livro_id):
        return (
            Livro.query
            .filter_by(id=livro_id)
            .with_for_update()
            .first()
        )

    def salvar(self, livro):
        db.session.add(livro)
        db.session.flush()
        return livro

    def excluir(self, livro):
        db.session.delete(livro)