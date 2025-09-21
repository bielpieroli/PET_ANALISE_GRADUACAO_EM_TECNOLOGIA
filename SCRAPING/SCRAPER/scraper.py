from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
import time
from tqdm import tqdm
from SCRAPER.curso import Curso
from SCRAPER.disciplina import Disciplina
from SCRAPER.unidade import Unidade

filtros = ["comput", "inform", "dados"]
# Encontra as durações ideal, máxima e mínima do curso no soup
def getDuracoes(soup):
    try:
        # classes das durações no html
        ideal = soup.find("span", class_="duridlhab")
        minima = soup.find("span", class_="durminhab")
        maxima = soup.find("span", class_="durmaxhab")

        # Cria um dicionario que relaciona o nome do tipo da duração ao seu valor em meses
        duracoes = {
            "ideal": ideal.get_text(strip=True) if ideal else "Não encontrada",
            "minima": minima.get_text(strip=True) if minima else "Não encontrada",
            "maxima": maxima.get_text(strip=True) if maxima else "Não encontrada"
        }

        return duracoes["ideal"], duracoes["minima"], duracoes["maxima"]

    except Exception as e:
        print(f"Erro ao extrair durações: {str(e)}")
        return None, None, None

# Retorna as disciplinas de maneira estruturada com base no html
def get_disciplinas(soup, driver):
    disciplinas_por_categoria = {}
    container = soup.find("div", id="gradeCurricular")
    if not container:
        return disciplinas_por_categoria

    # Agora capturamos todas as tabelas dentro de #gradeCurricular
    tabelas = container.find_all("table")

    # Cada tipo de disciplinas está em uma tabela específica
    for tabela in tabelas:
        linhas = tabela.find_all("tr")
        categoria_atual = None
        semestre_atual = None

        #Iterando pelas linhas da tabela, definirá o que está lendo pelo seu conteúdo
        for tr in linhas:
            tds = tr.find_all("td")
            if not tds:
                continue

            # td única com colspan=8 e texto contendo "Disciplinas" -> indica o tipo das disciplinas
            if len(tds) == 1 and tds[0].get("colspan") == "8" and "Disciplinas" in tds[0].text:
                categoria_atual = tds[0].text.strip()
                # garante que exista a chave para essa categoria
                if categoria_atual not in disciplinas_por_categoria:
                    disciplinas_por_categoria[categoria_atual] = {}
                semestre_atual = None
                continue

            # td com colspan=2 e texto contendo "Semestre" -> indica qual o semestre
            elif len(tds) >= 2 and tds[0].get("colspan") == "2" and "Semestre" in tds[0].text:
                semestre_atual = tds[0].text.strip()
                if categoria_atual and semestre_atual not in disciplinas_por_categoria[categoria_atual]:
                    disciplinas_por_categoria[categoria_atual][semestre_atual] = []
                continue

            # Ignora linha de Requisito (não estamos salvando os requisitos das matérias)
            elif any("Requisito" in td.text for td in tds):
                continue

            # 4) 8 colunas e <a class="disciplina"> no primeiro td -> linha de disciplina
            elif len(tds) == 8 and tds[0].find("a", class_="disciplina"):
                cod = tds[0].text.strip()
                nome = tds[1].text.strip()
                cr_aula = tds[2].text.strip()
                cr_trab = tds[3].text.strip()
                ch = tds[4].text.strip()
                ce = tds[5].text.strip()
                cp = tds[6].text.strip()
                atpa = tds[7].text.strip()
                try:
                # Clicar no código da disciplina
                    link_elem = driver.find_element(By.XPATH, f"//a[@data-coddis='{cod}']")
                    link_elem.click()

                    # Esperar o modal carregar
                    programa_elem = WebDriverWait(driver, 15).until(
                        EC.visibility_of_element_located((By.CSS_SELECTOR, "td.programa"))
                    )
                    programaDisciplina = programa_elem.text.strip()
                    # print(programaDisciplina)

                    # Fechar o modal
                    botao_fechar = WebDriverWait(driver, 10).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.ui-dialog-titlebar-close"))
                    )
                    botao_fechar.click()
                except Exception as e:
                    print(f"⚠️ Erro ao capturar programa da disciplina {cod}: {e}")
                    programaDisciplina = ""
                
                # encapsula num dicionário
                disc = {
                    "código": cod,
                    "nome": nome,
                    "cr_aula": cr_aula,
                    "cr_trab": cr_trab,
                    "ch": ch,
                    "ce": ce,
                    "cp": cp,
                    "atpa": atpa,
                    "programaDisciplina": programaDisciplina,
                }

                # adiciona à lista da categoria/semestre correspondente
                if categoria_atual and semestre_atual:
                    disciplinas_por_categoria[categoria_atual][semestre_atual].append(disc)
                continue

    return disciplinas_por_categoria

def web_scraping(nroUnidades):
    options = Options()
    options.add_argument("--log-level=3")  # Minimiza logs do Chrome

    service = Service() 
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://uspdigital.usp.br/jupiterweb/jupCarreira.jsp?codmnu=8275")
    time.sleep(3)

    dados_usp = {} # Dicionário para guardar todos os dados

    selectUnidade = Select(driver.find_element("id", "comboUnidade"))

    # Loop pelas unidades da USP
    for i in tqdm(range(1, min(nroUnidades+1, len(selectUnidade.options))), desc="Processando Unidades", unit="unidade", leave=False):  # pula a primeira opção (em branco)Add commentMore actions
        selectUnidade.select_by_index(i)
        time.sleep(0.3)
        nomeUnidade = selectUnidade.options[i].text

        # Cria Unidade caso nao exista
        if nomeUnidade not in dados_usp:
            nova_unidade = Unidade(nome=nomeUnidade)
            dados_usp[nomeUnidade] = nova_unidade

        # Atualiza o select de cursos após selecionar a unidade
        select_curso = Select(driver.find_element("id", "comboCurso"))

        # Loop pelos cursos
        for j in tqdm(range(1, len(select_curso.options)), desc=f"Cursos em {nomeUnidade[:10]}...", leave=False): 
            select_curso.select_by_index(j)
            time.sleep(0.2)

            nomeCurso = select_curso.options[j].text

            cursoTec = False
            for filtro in filtros:
                if filtro in nomeCurso.lower():
                    cursoTec = True
                
            if cursoTec == False:
                print(f"Curso {nomeCurso} não passou no filtro")
                continue
            
            # Clica no botão "Buscar" para abrir as informações do curso
            botaoBusca = driver.find_element("id", "enviar")
            botaoBusca.click()
            time.sleep(0.2)

            # Alguns cursos foram removidos e geram uma janela de erro falando 'Dados não encontrados'
            # Nesses casos, é necessário fechar a janela de erro e continuar a busca
            try:
                # Espera a aba "Grade Curricular" aparecer
                aba_grade = WebDriverWait(driver, 10).until(
                    EC.visibility_of_element_located((By.ID, "step4-tab"))
                )

                # Espera até que o overlay de loading desapareça
                WebDriverWait(driver, 10).until_not(
                    EC.presence_of_element_located((By.CLASS_NAME, "blockUI"))
                )

                # Muda para a aba "Grade Curricular"
                aba_grade.click()

                # Espera até que o overlay de loading desapareça de novo
                WebDriverWait(driver, 10).until_not(
                    EC.presence_of_element_located((By.CLASS_NAME, "blockUI"))
                )

                # Aqui podemos baixar os dados
                html = driver.page_source
                soup = BeautifulSoup(html, 'html.parser')

                durId, durMin, durMax = getDuracoes(soup)
                disciplinas_raw = get_disciplinas(soup, driver)

                # Listas para guardar os objetos Disciplina
                obrigatorias = []
                opt_eletivas = []
                opt_livres = []

                for categoria, semestres in disciplinas_raw.items():
                    for semestre, lista_disciplinas in semestres.items():
                        for d in lista_disciplinas:
                            
                            # Cria o objeto Disciplina com todos os dados
                            nova_disciplina = Disciplina(
                                codigo=d['código'], nome=d['nome'], credAula=d['cr_aula'],
                                credTrab=d['cr_trab'], cargaHoraria=d['ch'], cargaEstagio=d['ce'],
                                cargaPraticas=d['cp'], ATPA=d['atpa'], programaDisciplina=d['programaDisciplina']
                            )
                            if "Obrigatórias" in categoria:
                                obrigatorias.append(nova_disciplina)
                            elif "Optativas Eletivas" in categoria:
                                opt_eletivas.append(nova_disciplina)
                            elif "Optativas Livres" in categoria:
                                opt_livres.append(nova_disciplina)

                # Cria o objeto Curso com todos os dados
                novo_curso = Curso(
                    nome=nomeCurso, unidade=nomeUnidade, duracaoIdeal=durId,
                    duracaoMinima=durMin, duracaoMaxima=durMax,
                    discObrigatorias=obrigatorias, discOptEletivas=opt_eletivas,
                    discOptLivres=opt_livres
                )

                # Adiciona curso na Unidade atual
                unidade_atual = dados_usp[nomeUnidade]
                unidade_atual.adicionar_curso(novo_curso)

                driver.find_element("id", "step1-tab").click()
                time.sleep(1)

            except Exception as e:
                try:
                    botao_fechar = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, "//span[text()='Fechar']/parent::button"))
                    )
                    botao_fechar.click()
                except:
                    print("Botão 'Fechar' não apareceu a tempo.")

    driver.quit()
    return dados_usp
