class Disciplina:
    """
    Representa uma disciplina acadêmica e todos os seus dados curriculares.

    Atributos:
        codigo (str): O código oficial da disciplina.
        nome (str): O nome completo da disciplina.
        credAula (str): O número de créditos-aula.
        credTrab (str): O número de créditos-trabalho.
        cargaHoraria (str): A carga horária total da disciplina em horas.
        cargaEstagio (str): A carga horária de estágio, se houver.
        cargaPraticas (str): A carga horária de Práticas como Componentes Curriculares.
        ATPA (str): A carga horária de Atividades Teórico-Práticas de Aprofundamento.
    """
    def __init__(self, codigo=None, nome=None, credAula=None, credTrab=None, 
                cargaHoraria=None, cargaEstagio=None, cargaPraticas=None, ATPA=None, programaDisciplina=None):
        self.codigo = codigo
        self.nome = nome
        self.credAula = credAula
        self.credTrab = credTrab
        self.cargaHoraria = cargaHoraria
        self.cargaEstagio = cargaEstagio
        self.cargaPraticas = cargaPraticas
        self.ATPA = ATPA
        self.programaDisciplina = programaDisciplina

    def __str__(self):
        """
        Retorna uma representação em string resumida da disciplina.
        """
        return (f"Disciplina: {self.nome} (Código: {self.codigo})\n"
                f"Créditos Aula: {self.credAula} | Créditos Trabalho: {self.credTrab}\n"
                f"Carga Horária: {self.cargaHoraria}h | ATPA: {self.ATPA}\n"
                f"Programa: {self.programaDisciplina}\n")
