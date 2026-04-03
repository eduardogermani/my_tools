# encoding: utf-8
import requests
import pandas as pd
import bs4 as bs
import time
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry
import logging
import json
from tqdm import tqdm
import os

#se nao quiser rodas as etapas 1 e 2
pulaEtapas1e2 = True
# se nao quiser rodar todas as linhas na etapa 3
exec_range = [0,9999]  #registros a executar a coleta de horarios [>=inicial, <final], começa no 0.

#lista_json = r'D:\DATA\OneDrive\Git\Python\WebScraping\Moovit\ListaDeLinhas_peq.json'
lista_json = r'D:\DATA\OneDrive\Git\Python\WebScraping\Moovit\ListaDeLinhas.json'
dbout_csv = r'D:\DATA\OneDrive\Git\Python\WebScraping\Moovit\DbDeLinhas.csv'


# Configuração do logging
logging.basicConfig(
    filename=r'D:\DATA\OneDrive\Git\Python\WebScraping\Moovit\ListaDeLinhas.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Script para extrair o quadro de horários de partida das linhas de ônibus da Região Metropolitana de São Paulo
# consulta o site Moovit

def create_session():
    session = requests.Session()
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[500, 502, 503, 504]
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

urls = [
    r'https://moovitapp.com/index/pt-br/transporte_p%C3%BAblico-linesIndex-Sao_Paulo-1-242',
    r'https://moovitapp.com/index/pt-br/transporte_p%C3%BAblico-linesIndex-Sao_Paulo-2-242']


header = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest"
}

def contem_semana(var, semana):
    # Converte a string var para minúsculas para evitar problemas com maiúsculas/minúsculas
    var_lower = var.lower()
    # Verifica se qualquer palavra da tupla semana (em minúsculas) está em var_lower
    return any(dia in var_lower for dia in semana)

def tem_comum(lista1, semana):
    lista1_lower = [item.lower() for item in lista1]
    #return any(item.lower() in semana for item in lista1_lower)
    return any(contem_semana(item, semana) for item in lista1_lower)
#                           0         1              2                  3                 4
# dlinhas = {linha: [nomeLinhaIda, linhref, linkProgramacaoIda, nomeLinhaVolta, linkProgramacaoVolta]
dlinhas = {}
session = create_session()
semana = ('dias úteis','segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo', 'feriado', 'feriados', 'segunda', 'terça', 'quarta', 'quinta', 'sexta')

def safe_request(url, headers, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            response = session.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response
        except (requests.RequestException, requests.Timeout) as e:
            logging.warning(f"Tentativa {attempt + 1} falhou para {url}: {str(e)}")
            if attempt < max_attempts - 1:
                time.sleep(2 ** attempt)
            continue
    logging.error(f"Falha ao acessar {url} após {max_attempts} tentativas")
    return None

_ = os.system('cls')

if not pulaEtapas1e2:
    ####
    print("Primeira etapa: coletar links das linhas") 
    for url in urls:
        response = safe_request(url, header)
        if response is None:
            logging.error(f"Falha ao acessar página inicial {url}")
            continue
            
        soup = bs.BeautifulSoup(response.text, 'lxml')
        containers = soup.find_all("ul", class_="links-container")
        
        if not containers:
            logging.warning(f"Nenhum container encontrado em {url}")
            continue
            
        for container in containers:
            items = container.find_all('li')
            for item in items:
                link = item.find('a')
                if link:
                    name = link.text.strip()
                    href = link.get('href')
                    dlinhas[name] = ['', href, '', '', '']
        time.sleep(1)

    ####
    print("Segunda etapa: coletar links de programação") 

    tqdm_linhas=tqdm(dlinhas)

    for linha in tqdm_linhas:
        tqdm_linhas.set_description(f'linha {linha}')

        linhref = dlinhas[linha][1]
        response = safe_request(linhref, header)
        if response is None:
            logging.error(f"Falha ao acessar página da linha {linha}")
            continue
            
        soup = bs.BeautifulSoup(response.text, 'lxml')
        
        try:
            linkProgramacaoIda = soup.find("a", class_="schedule-view-link desktop")
            if linkProgramacaoIda:
                linkProgramacaoIda = linkProgramacaoIda.get('href')
            else:
                logging.warning(f"Link de programação de ida não encontrado para {linha}")
                continue
                
            secaoVolta = soup.find("div", class_="info-section other-directions")
            if secaoVolta:
                nomeLinhaVolta = secaoVolta.find('span').text.strip()
                links = secaoVolta.find_all('a')
                linkProgramacaoVolta = links[1].get('href') if len(links) > 1 else ''
            else:
                logging.warning(f"Seção de volta não encontrada para {linha}")
                continue
                
            dlinhas[linha] = ['', linhref, linkProgramacaoIda, nomeLinhaVolta, linkProgramacaoVolta]
        except AttributeError as e:
            logging.error(f"Erro ao processar elementos da página para {linha}: {str(e)}")
        time.sleep(1)

    #salva em json caso proxima etapa de erro (nao tem que rodar tudo novamente)
    dlinhas_json = json.dumps(dlinhas)
    with open(lista_json, 'w',encoding='iso-8859-1') as f:
        json.dump(dlinhas, f)
else:
    with open(lista_json, 'r',encoding='iso-8859-1') as f:
        dlinhas = json.load(f)

###
print("Terceira etapa: coletar horários")
df_programacao = pd.DataFrame(columns=['LINHA', 'TABELA', 'HORARIO'])

#filtra as linhas na faixa especificada pelo usuario (exec_range)
#dlinhas = dlinhas.iloc[exec_range[0]:exec_range[1]]
dlinhas = dict(list(dlinhas.items())[exec_range[0]:exec_range[1]])

tqdm_linhas=tqdm(dlinhas)
for linha in tqdm_linhas:
    tqdm_linhas.set_description(f'linha {linha}')

    if dlinhas[linha][3]:
        iv=[0,1]
    else:
        iv=[0]
    for idaEVolta in iv:
        if idaEVolta == 0:
            nomelinha = ''
            linkprog = dlinhas[linha][2]
            direction = "ida"
        else:
            nomelinha = dlinhas[linha][3]
            linkprog = dlinhas[linha][4]
            direction = "volta"
            
        if not linkprog:
            logging.warning(f"Link de programação não disponível para {linha} ({direction})")
            continue
            
        response = safe_request(linkprog, header)
        if response is None:
            logging.error(f"Falha ao acessar programação de {linha} ({direction})")
            continue
            
        soup = bs.BeautifulSoup(response.text, 'lxml')
        
        if idaEVolta == 0:
            try:
                nomelinha = soup.find("div", class_="line-title").find("h1").text.strip()
                nomelinha = nomelinha.replace(' Horários', '')
            except AttributeError:
                logging.warning(f"Nome da linha não encontrado para {linha} ({direction})")
                continue
    
        try:
            tabela_titulos = soup.find_all("h2", class_="table-title")
        except AttributeError: 
            logging.error(f"nome da tabela de horários não encontrada para {linha} ({direction})")
            continue

        for index,tabela in enumerate(soup.find_all("table")):
            if not tabela or not tabela.tbody:
                logging.error(f"Tabela de horários não encontrada para {linha} ({direction})")
                continue

            if tabela_titulos:
                tabela_titulo = tabela_titulos[index].text.strip().replace(' Horários', '')

            headers = [th.text.strip() for th in tabela.thead.find_all('th')]
            #if tem_comum(headers,semana) and not contem_semana(tabela_titulo,semana) and tabela_titulo[:10]=="Partida de": #se tiver algum dia da semana no header e nao no nome da tabela
            if tem_comum(headers,semana) and tabela_titulo[:10]=="Partida de": #se tiver algum dia da semana no header e nao no nome da tabela
                tipo_tabela = "Dados em colunas"
            #elif not tem_comum(headers,semana) and contem_semana(tabela_titulo,semana) and "Estação" in headers: #se nao tiver dia da semana no header mas tiver no nome da tabela e tem Estação no header
            elif not tem_comum(headers,semana) and contem_semana(tabela_titulo,semana) and headers[0]=="Estação": #se nao tiver dia da semana no header mas tiver no nome da tabela e tem Estação no header
                tipo_tabela = "Dados na primeira linha"
            elif not tem_comum(headers,semana) and contem_semana(tabela_titulo,semana): #se nao tiver dia da semana no header mas tiver no nome da tabela
                tipo_tabela = "Dados na primeira coluna"
            else:
                logging.error(f"Tipo de tabela desconhecido para {linha} ({direction})")
                continue

            success = False
            if tipo_tabela == "Dados em colunas":
                for row in tabela.tbody.find_all('tr'):
                    for index,column in enumerate(row.find_all('td')):
                        try:
                            new_row = pd.DataFrame({'LINHA': [nomelinha], 'TABELA': [headers[index]], 'HORARIO': [column.text.strip()]})
                            df_programacao = pd.concat([df_programacao, new_row], ignore_index=True)
                            success = True
                        except IndexError:
                            logging.error(f"Erro ao processar colunas da tabela para {linha} ({direction})")
            elif tipo_tabela == "Dados na primeira linha":
                row = tabela.tbody.find_all('tr')[0]
                for column in row.find_all('td')[1:]:
                    try:
                        new_row = pd.DataFrame({'LINHA': [nomelinha], 'TABELA': [tabela_titulo], 'HORARIO': [column.text.strip()]})
                        df_programacao = pd.concat([df_programacao, new_row], ignore_index=True)
                        success = True
                    except IndexError:
                        logging.error(f"Erro ao processar colunas da tabela para {linha} ({direction})")
            elif tipo_tabela == "Dados na primeira coluna":
                for row in tabela.tbody.find_all('tr'):
                    column = row.find_all('td')[0]
                    try:
                        new_row = pd.DataFrame({'LINHA': [nomelinha], 'TABELA': [tabela_titulo], 'HORARIO': [column.text.strip()]})
                        df_programacao = pd.concat([df_programacao, new_row], ignore_index=True)
                        success = True
                    except IndexError:
                        logging.error(f"Erro ao processar colunas da tabela para {linha} ({direction})")

        if success:
            logging.info(f"Tabela de horários extraída com sucesso para {linha} ({direction})")
        else:
            logging.error(f"Falha ao extrair horários para {linha} ({direction}) - nenhum dado válido encontrado")

        #try:
        #    df_programacao.to_csv(dbout_csv, index=False, mode='a')
        #    logging.info(f"Dados salvos com sucesso em {dbout_csv}")
        #except Exception as e:
        #    logging.error(f"Erro ao salvar arquivo CSV: {str(e)}")        
        time.sleep(1)

# Salvar resultado
try:
    #df_programacao.to_csv(dbout_csv, index=False, encoding='iso-8859-1')
    df_programacao.to_csv(dbout_csv, index=False, encoding='utf-8')
    logging.info(f"Dados salvos com sucesso em {dbout_csv}")
except Exception as e:
    logging.error(f"Erro ao salvar arquivo CSV: {str(e)}")
