class ErroNegocio(Exception):
    pass


class RecursoNaoEncontrado(ErroNegocio):
    pass


class Conflito(ErroNegocio):
    pass


class DadosInvalidos(ErroNegocio):
    pass