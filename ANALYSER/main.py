import json

from collections import Counter

with open("./dados_usp.json", "r", encoding="utf-8") as f:
  dados_usp = json.load(f)

dicio = {}

for chave, valor in dados_usp.items():
    for curso in valor["cursos"]:
        disciplinasCurso = []
        disciplinasCurso.extend(curso.get("discObrigatorias", []))
        disciplinasCurso.extend(curso.get("discOptEletivas", []))
        disciplinasCurso.extend(curso.get("discOptLivres", []))
        dicio[curso["nome"]] = []
        for disc in disciplinasCurso:
            disciplina = {}
            nome_completo = f"{disc['nome']} ({disc['codigo']})"
            disciplina[nome_completo] = disc["programaDisciplina"]
            dicio[curso["nome"]].append(disciplina)

            # print(disc["programaDisciplina"])

            # print("-" * 50)

def converter(obj):
    if hasattr(obj, "__dict__"):
        return obj.__dict__
    else:
        return str(obj)
    

with open("./dados_semi_filtrados.json", "w", encoding="utf-8") as f:
    json.dump(dicio, f, ensure_ascii=False, indent=4, default=converter)