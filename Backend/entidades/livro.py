from config.database import db


class Livro(db.Model):
    __tablename__ = "livros"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    autor = db.Column(db.String(120), nullable=False)
    codigo_isbn = db.Column(db.String(20), nullable=False, unique=True)
    categoria = db.Column(db.String(80), nullable=False)
    quantidade_disponivel = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    emprestimos = db.relationship(
        "Emprestimo",
        back_populates="livro"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "codigo_isbn": self.codigo_isbn,
            "categoria": self.categoria,
            "quantidade_disponivel": self.quantidade_disponivel
        }