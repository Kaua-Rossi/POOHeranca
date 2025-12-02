from .entidade import Entidade

class Curso(Entidade):
    def __init__(self, nome, id_curso):
        super().__init__(nome)
        self.id_curso = id_curso

    def __str__(self):
        return f"Curso: {super().__str__()} (ID: {self.id_curso})"