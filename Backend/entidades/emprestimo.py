from datetime import datetime, timezone

from config.database import db


class Emprestimo(db.Model):
    __tablename__ = "emprestimos"

    id = db.Column(db.Integer, primary_key=True)

    livro_id = db.Column(
        db.Integer,
        db.ForeignKey("livros.id"),
        nullable=False
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey("usuarios.id"),
        nullable=False
    )

    data_emprestimo = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    data_prevista_devolucao = db.Column(
        db.Date,
        nullable=False
    )

    data_devolucao = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="emprestado"
    )

    livro = db.relationship(
        "Livro",
        back_populates="emprestimos"
    )

    usuario = db.relationship(
        "Usuario",
        back_populates="emprestimos"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "livro_id": self.livro_id,
            "usuario_id": self.usuario_id,
            "data_emprestimo": (
                self.data_emprestimo.isoformat()
                if self.data_emprestimo else None
            ),
            "data_prevista_devolucao": (
                self.data_prevista_devolucao.isoformat()
            ),
            "data_devolucao": (
                self.data_devolucao.isoformat()
                if self.data_devolucao else None
            ),
            "status": self.status
        }