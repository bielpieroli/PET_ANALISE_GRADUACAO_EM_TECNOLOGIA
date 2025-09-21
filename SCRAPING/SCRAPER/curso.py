class Curso:
    """
    Representa um curso oferecido por uma unidade da USP.

    Atributos:
        nome (str): O nome oficial do curso.
        unidade (str): A unidade da USP que oferece o curso.
        duracaoIdeal (str): A duração ideal do curso em semestres.
        duracaoMinima (str): A duração mínima para a conclusão do curso.
        duracaoMaxima (str): A duração máxima para a conclusão do curso.
        discObrigatorias (list): Lista de objetos Disciplina obrigatórias.
        discOptLivres (list): Lista de objetos Disciplina optativas livres.
        discOptEletivas (list): Lista de objetos Disciplina optativas eletivas.
    """
    def __init__(self, nome=None, unidade=None, duracaoIdeal=None, duracaoMinima=None, 
                duracaoMaxima=None, discObrigatorias=None, discOptLivres=None, discOptEletivas=None):
        """
        Inicializa um objeto Curso com todos os seus atributos.
        """
        self.nome = nome
        self.unidade = unidade
        self.duracaoIdeal = duracaoIdeal
        self.duracaoMinima = duracaoMinima
        self.duracaoMaxima = duracaoMaxima
        self.discObrigatorias = discObrigatorias or []
        self.discOptLivres = discOptLivres or []
        self.discOptEletivas = discOptEletivas or []

    def __str__(self):
        """
        Retorna uma representação em string resumida do curso.
        """
        return (f"Curso: {self.nome}\n"
                f"Unidade: {self.unidade}\n"
                f"Duração: Ideal={self.duracaoIdeal}, Mín={self.duracaoMinima}, Máx={self.duracaoMaxima} semestres\n"
                f"Total Disciplinas: Obrigatórias={len(self.discObrigatorias)}, "
                f"Opt. Eletivas={len(self.discOptEletivas)}, "
                f"Opt. Livres={len(self.discOptLivres)}")

    def imprimir_informacoes(self):
        """
        Imprime um relatório completo do curso, incluindo a lista de todas as suas disciplinas.
        """
        print(self)
        print("\nDisciplinas Obrigatórias:")
        for disc in self.discObrigatorias:
            print(f" - {disc.nome} ({disc.codigo})")
        
        print("\nDisciplinas Optativas Eletivas:")
        for disc in self.discOptEletivas:
            print(f" - {disc.nome} ({disc.codigo})")
            
        print("\nDisciplinas Optativas Livres:")
        for disc in self.discOptLivres:
            print(f" - {disc.nome} ({disc.codigo})")
