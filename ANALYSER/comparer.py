from rapidfuzz import fuzz
import json
from itertools import combinations

with open("./dados_formatados.json", "r", encoding="utf-8") as f:
    dados_usp = json.load(f)

disciplinas = [] 
for curso, materias in dados_usp.items():
    for materia in materias:
        nome_disciplina = list(materia.keys())[0]
        programa = list(materia.values())[0]
        disciplinas.append((nome_disciplina, programa))

pares_similares = []

for (nome1, prog1), (nome2, prog2) in combinations(disciplinas, 2):
    # Calcula similaridade
    ratio = fuzz.ratio(prog1, prog2)
    pares_similares.append((nome1, nome2, ratio))

pares_similares.sort(key=lambda x: x[2], reverse=True)

for nome1, nome2, ratio in pares_similares[-100:]:
    print(f"{nome1} <> {nome2} => Similaridade: {ratio}")
