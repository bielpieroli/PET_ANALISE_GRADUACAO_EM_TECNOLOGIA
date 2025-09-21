import unicodedata
from SCRAPER.curso import Curso
from rapidfuzz import process, fuzz

class Unidade:
    """
    Representa uma Unidade acadêmica da USP.

    Atributos:
        nome (str): O nome oficial da Unidade.
        cursos (list[Curso]): Uma lista que armazena os objetos Curso pertencentes a esta unidade.
    """
    def __init__(self, nome: str):
        self.nome = nome
        self.cursos = []

    def adicionar_curso(self, curso: Curso):
        """Adiciona o curso à lista de cursos"""
        if isinstance(curso, Curso):
            self.cursos.append(curso)
    
    def __str__(self):
        """Método toString da Unidade, mostrando apenas o nome e total de cursos contidos"""
        return f"Unidade: {self.nome}\nTotal de Cursos: {len(self.cursos)}"

    def imprimir_cursos(self):
        """ Impressão do nome da unidades e os cursos nela compreendidos"""
        print(f"\n[ {self.nome} ]")
        if self.cursos:
            for curso in self.cursos:
                print(f"  - {curso.nome}")
        else:
            print("  (Nenhum curso encontrado para esta unidade)")

    def buscar_curso_por_nome(self, nome_curso):
        """Busca sequencialmente pelo curso, a partir de seu nome"""
        for curso in self.cursos:
            if curso.nome.lower() == nome_curso.lower():
                return curso
        return None
