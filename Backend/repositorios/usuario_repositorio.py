from config.database import db
from entidades.usuario import Usuario


class UsuarioRepositorio:

    def listar(self):
        return Usuario.query.order_by(Usuario.id).all()

    def buscar_por_id(self, usuario_id):
        return db.session.get(Usuario, usuario_id)

    def buscar_por_email(self, email):
        return Usuario.query.filter_by(email=email).first()

    def salvar(self, usuario):
        db.session.add(usuario)
        db.session.flush()
        return usuario

    def excluir(self, usuario):
        db.session.delete(usuario)