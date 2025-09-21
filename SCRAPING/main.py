# SCRAPING PARA A PESQUISA SOBRE OS CURSOS DE TECNOLOGIA DA USP

import SCRAPER.scraper as scraper
from sys import argv
from math import inf
import json

def converter(obj):
    if hasattr(obj, "__dict__"):
        return obj.__dict__
    else:
        return str(obj)
    
def main():
    # O usuário pode usar o comando 'python3 main.py' diretamente ou usar um número 'python3 main.py 3' para limitar a 3 unidades no Scraping
    nroUnidades = inf if len(argv) == 1 else int(argv[1])

    # O scraper é acionado, retornando os dados da usp na forma de um dicionário
    print("🚗 Iniciando o scraper para buscar os dados mais recentes da USP...")
    dados_usp = scraper.web_scraping(nroUnidades) 

    with open("../dados_usp.json", "w", encoding="utf-8") as f:
        json.dump(dados_usp, f, ensure_ascii=False, indent=4, default=converter)

    print("✅ Dados salvos em 'dados_usp.json' com sucesso!")

if __name__ == "__main__":
    main()