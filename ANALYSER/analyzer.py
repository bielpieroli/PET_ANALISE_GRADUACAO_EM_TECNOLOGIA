import json
from rapidfuzz import process, fuzz
import re
from unidecode import unidecode

with open("./dados_semi_filtrados.json", "r", encoding="utf-8") as f:
  dados_usp = json.load(f)


palavras_ignoradas = [
    "a", "o", "e", "ou", "de", "do", "da", "dos", "das", "em", "no", "na",
    "nos", "nas", "por", "para", "com", "sem", "sob", "sobre", "se", "que",
    "um", "uma", "uns", "umas", "ser", "sendo", "como", "mas", "mais", "sua",
    "seu", "este", "esta", "isto", "esse", "essa", "isso", "aquele", "aquela",
    "aquilo", "são", "foi", "era", "foram", "eram", "está", "estão", "esteja",
    "estejam", "seja", "sejam", "pelo", "pela", "pelos", "pelas", "qual",
    "quais", "quem", "cujo", "cuja", "cujos", "cujas", "ao", "aos", "à", "às",
    "onde", "quando", "porque", "pois", "portanto", "assim", "então", "contudo",
    "todavia", "entretanto", "enquanto", "desde", "até", "através", "seu",
    "seus", "sua", "suas", "meu", "meus", "minha", "minhas", "teu", "teus",
    "tua", "tuas", "nosso", "nossos", "nossa", "nossas", "vosso", "vossos",
    "vossa", "vossas", "dele", "deles", "dela", "delas", "introdução", "conceitos",
    "aspectos", "gerais", "básicos", "fundamentos", "teoria", "prática", "estudo",
    "desenvolvimento", "aplicações", "uso", "utilização", "métodos", "técnicas",
    "análise", "incluindo", "através", "sobre", "seus", "suas", "(e)" , "à", 
]

caracteres_ignorados = set(["-", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", ".", "(", ")", "*", ";", ":", ",", "/", "%", "=", "&", "$", " "" "])



def tiraPalavrasComunsNormalizando(text):
    texto = unidecode(text.lower())
    palavras = texto.split()
    novoTexto = []

    for palavra in palavras:
        palavra = "".join([letra for letra in palavra if letra not in caracteres_ignorados])
        if palavra and palavra not in palavras_ignoradas:
            novoTexto.append(palavra)

    return " ".join(novoTexto)

for chave, valor in dados_usp.items():
  for materia in valor:
      nome_disciplina = list(materia.keys())[0]
      programa = list(materia.values())[0]
      
      programa = tiraPalavrasComunsNormalizando(programa)
      materia[nome_disciplina] = programa


def converter(obj):
    if hasattr(obj, "__dict__"):
        return obj.__dict__
    else:
        return str(obj)
    

with open("./dados_formatados.json", "w", encoding="utf-8") as f:
    json.dump(dados_usp, f, ensure_ascii=False, indent=4, default=converter)



      
    


