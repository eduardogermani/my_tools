# encoding: utf-8
#
# Script para obter latitudes e longitudes de uma lista de endereços em CSV
# via scraping do Google Maps (sem API key).
#
# Estratégia:
#   1. Abre a URL do Google Maps com o endereço buscado.
#   2. Aguarda o redirecionamento — o Maps resolve o endereço e reescreve a URL.
#   3. Detecta se o resultado é lugar único (/maps/place/...) ou lista (/maps/search/...):
#      - Lugar único  → extrai coordenadas diretamente da URL (confiável ✅)
#      - Lista        → clica no 1º resultado para navegar ao lugar único (confiável ✅)
#                       Sem esse passo, a URL teria o centroide do zoom, não o endereço ❌
#   4. Valida se as coordenadas estão dentro da região metropolitana de SP + Sorocaba.
#   5. Se estiver fora da região (ou não encontrar), faz nova tentativa acrescentando
#      ", São Paulo, SP, Brasil" ao endereço.
#   6. Salva o resultado em CSV com status de cada geocodificação.

import re
import asyncio
import logging
import pandas as pd
from pathlib import Path
from playwright.async_api import async_playwright
from playwright_stealth import Stealth


# ---------------------------------------------------------------------------
# CONFIGURAÇÕES
# ---------------------------------------------------------------------------

# Intervalo de linhas do CSV a processar (base 0, inclui inicial, exclui final)
EXEC_RANGE = [0, 9999999]

# Pastas e arquivos — ajuste para o seu ambiente
PASTA = Path(r"D:/DATA/OneDrive/Git/my_tools/Python/WebScraping/Endereco2Coord/GoogleMapsFree/")
ARQUIVO_IN  = PASTA / "ListaDeEstacoes.csv"
ARQUIVO_OUT = PASTA / "ListaDeEstacoes_Coord_2.csv"
ARQUIVO_OUT_TMP = PASTA / "ListaDeEstacoes_Coord_tmp_2.csv"
ARQUIVO_LOG = PASTA / "end2coord2.log"

# Coluna do CSV que contém os endereços
COLUNA_ENDERECO = "nome_estacao"
COLUNA_EMPRESA = "nome_empresa"

# Separador do arquivo CSV
SEP = ","

# Sufixo adicionado na segunda tentativa quando as coordenadas estão fora da região
SUFIXO_RETRY = ", Sorocaba, SP, Brasil"
D_SUFIXO = {"BRT Sorocaba":", Sorocaba, SP, Brasil", "Viação Cometa":", Brasil", "City+ Sorocaba":", Sorocaba, SP, Brasil","CONSOR - Consórcio Sorocaba":", Sorocaba, SP, Brasil","MOV ITU - URBANO":", Itu, SP, Brasil","Mov Boituva":", Boituva, SP, Brasil","City+ Votorantim":", Votorantim, SP, Brasil","Viação Tieteense":", Tiete, SP, Brasil","Expresso Porto Feliz":", Porto Feliz, SP, Brasil","SOU Salto":", Salto, SP, Brasil","Movili Transportes":", Sorocaba, SP, Brasil","EMTU":", Sorocaba, SP, Brasil"}


# Bounding box aproximada: Grande SP + Sorocaba (com margem generosa)
# Lat: -24.5 a -22.5 | Lon: -48.5 a -45.5
REGIAO = {
    "lat_min": -24.2,
    "lat_max": -22.8,
    "lon_min": -48.4,
    "lon_max": -46.0,
}

# Tempo máximo (ms) para aguardar a URL mudar após navegação
TIMEOUT_REDIRECT_MS = 15_000

# Pausa entre requisições para não sobrecarregar o servidor (segundos)
PAUSA_ENTRE_REQ = 2.0

# Categorias do Google Maps que indicam pontos de transporte público.
# O script prioriza resultados cujo subtítulo de categoria contenha algum desses termos.
# Insensível a maiúsculas/acentos — ajuste conforme necessário.
CATEGORIAS_TRANSPORTE = [
    "ponto de ônibus",
    "ponto de onibus",
    "estação de ônibus",
    "estacao de onibus",
    "terminal de ônibus",
    "terminal de onibus",
    "estação de metrô",
    "estacao de metro",
    "estação de trem",
    "estacao de trem",
    "terminal",
    "embarque",
]

# ---------------------------------------------------------------------------
# LOGGING
# ---------------------------------------------------------------------------

logging.basicConfig(
    filename=ARQUIVO_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
console = logging.StreamHandler()
console.setLevel(logging.INFO)
console.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logging.getLogger().addHandler(console)

# ---------------------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ---------------------------------------------------------------------------

def coords_na_regiao(lat: float, lon: float) -> bool:
    """Verifica se as coordenadas estão dentro da bounding box da região alvo."""
    return (
        REGIAO["lat_min"] <= lat <= REGIAO["lat_max"]
        and REGIAO["lon_min"] <= lon <= REGIAO["lon_max"]
    )


def extrair_coords_da_url(url: str) -> tuple[float, float] | None:
    """
    Extrai latitude e longitude da URL do Google Maps.

    O Maps usa dois formatos possíveis:
      - /@LAT,LONG,zoom          (lugar específico)
      - /search/.../@LAT,LONG,zoom  (resultado de busca)
    """
    match = re.search(r"/@(-?\d+\.\d+),(-?\d+\.\d+)", url)
    if match:
        lat = float(match.group(1))
        lon = float(match.group(2))
        return lat, lon
    return None


def montar_url(endereco: str) -> str:
    """Monta a URL de busca no Google Maps para um endereço."""
    endereco_encoded = endereco.strip().replace(" ", "+").replace(",", "%2C")
    return f"https://www.google.com.br/maps/search/{endereco_encoded}"


# ---------------------------------------------------------------------------
# SCRAPING
# ---------------------------------------------------------------------------

def eh_lista_de_resultados(url: str) -> bool:
    """
    Retorna True se o Maps mostrou uma lista de resultados (múltiplos pins),
    False se navegou direto para um lugar único.

    Lugar único  → URL contém /maps/place/
    Lista        → URL contém /maps/search/
    """
    return "/maps/search/" in url


async def buscar_coords(page, endereco: str) -> tuple[tuple[float, float] | None, str]:
    """
    Navega até o Google Maps com o endereço dado e extrai as coordenadas
    do lugar único encontrado.

    Quando há múltiplos resultados, o Maps exibe uma lista e faz zoom para
    caber todos os pins — a URL nesse caso contém o centroide do zoom, não
    um endereço real. Para contornar isso, clicamos no primeiro resultado
    da lista, forçando a navegação para um lugar único com coordenada precisa.

    Retorna: ((lat, lon) ou None, tipo: 'lugar_unico' | 'primeiro_da_lista' | 'sem_resultado')
    """
    url = montar_url(endereco)
    logging.info(f"Acessando: {url}")

    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=TIMEOUT_REDIRECT_MS)
    except Exception as e:
        logging.warning(f"Erro ao carregar página: {e}")
        return None, "sem_resultado"

    # Aguarda a URL ter coordenadas
    try:
        await page.wait_for_url(re.compile(r"/@-?\d+\.\d+,-?\d+\.\d+"), timeout=TIMEOUT_REDIRECT_MS)
    except Exception:
        await asyncio.sleep(3)

    url_apos_load = page.url
    logging.info(f"URL após load: {url_apos_load}")

    # --- Lugar único: coordenada direta, confiável ---
    if not eh_lista_de_resultados(url_apos_load):
        coords = extrair_coords_da_url(url_apos_load)
        return coords, "lugar_unico"

    # --- Lista de resultados: tenta priorizar card de transporte público ---
    logging.info("Lista de resultados detectada — buscando card de transporte...")
    try:
        # Aguarda os cards carregarem
        await page.wait_for_selector("a[href*='/maps/place/']", timeout=5_000)

        # Coleta todos os links de resultado visíveis na lista lateral
        cards = await page.locator("a[href*='/maps/place/']").all()
        logging.info(f"  {len(cards)} card(s) encontrado(s) na lista.")

        card_escolhido = None
        tipo_escolha = "primeiro_da_lista"

        for card in cards:
            # O subtítulo de categoria fica em um <span> ou <div> dentro do card.
            # Tenta ler todo o texto do card para comparar com as categorias alvo.
            try:
                texto = (await card.inner_text()).lower()
            except Exception:
                continue

            # Normaliza removendo acentos para comparação mais robusta
            texto_norm = (texto
                .replace("ô", "o").replace("ó", "o").replace("ò", "o")
                .replace("ã", "a").replace("â", "a").replace("á", "a")
                .replace("é", "e").replace("ê", "e")
                .replace("í", "i").replace("ú", "u").replace("ç", "c"))

            for categoria in CATEGORIAS_TRANSPORTE:
                cat_norm = (categoria
                    .replace("ô", "o").replace("ó", "o").replace("ò", "o")
                    .replace("ã", "a").replace("â", "a").replace("á", "a")
                    .replace("é", "e").replace("ê", "e")
                    .replace("í", "i").replace("ú", "u").replace("ç", "c"))
                if cat_norm in texto_norm:
                    card_escolhido = card
                    tipo_escolha = "transporte_da_lista"
                    logging.info(f"  ✅ Card de transporte encontrado (categoria: '{categoria}')")
                    break
            if card_escolhido:
                break

        # Se não encontrou nenhum card de transporte, usa o primeiro da lista
        if card_escolhido is None:
            card_escolhido = cards[0] if cards else None
            logging.info("  Nenhum card de transporte — usando o 1º resultado.")

        if card_escolhido is None:
            raise Exception("Nenhum card disponível na lista.")

        await card_escolhido.click()
        await page.wait_for_url(re.compile(r"/maps/place/"), timeout=TIMEOUT_REDIRECT_MS)

    except Exception as e:
        logging.warning(f"Não foi possível selecionar resultado da lista: {e}")
        coords = extrair_coords_da_url(url_apos_load)
        return coords, "centroide_zoom"

    url_final = page.url
    logging.info(f"URL após clicar no card: {url_final}")
    coords = extrair_coords_da_url(url_final)
    return coords, tipo_escolha


async def geocodificar_endereco(page, endereco: str, endereco_sufixo: str) -> dict:
    """
    Tenta geocodificar um endereço com até duas tentativas:
      1ª: endereço original
      2ª: endereço + sufixo da região (se fora da bbox, resultado ambíguo ou sem resultado)

    Retorna dict com: endereco_original, endereco_usado, lat, lon, tipo, status
    """
    resultado = {
        "endereco_original": endereco,
        "endereco_usado": endereco_sufixo,
        "lat": None,
        "lon": None,
        "tipo": None,       # lugar_unico | primeiro_da_lista | centroide_zoom | sem_resultado
        "status": "nao_encontrado",
    }

    # --- 1ª tentativa: endereço original ---
    coords, tipo = await buscar_coords(page, endereco_sufixo)

    if coords:
        lat, lon = coords
        if coords_na_regiao(lat, lon):
            resultado.update(lat=lat, lon=lon, tipo=tipo, status="ok")
            logging.info(f"✅ OK ({tipo}): {endereco_sufixo} → ({lat}, {lon})")
            return resultado
        else:
            logging.warning(f"⚠️  Fora da região ({tipo}): {endereco_sufixo} → ({lat}, {lon}). Tentando sem sufixo...")
    else:
        logging.warning(f"⚠️  Sem resultado: {endereco_sufixo}. Tentando sem sufixo...")

    await asyncio.sleep(PAUSA_ENTRE_REQ)

    # --- 2ª tentativa: adiciona sufixo da região ---
    coords2, tipo2 = await buscar_coords(page, endereco)

    if coords2:
        lat2, lon2 = coords2
        if coords_na_regiao(lat2, lon2):
            resultado.update(endereco_usado=endereco, lat=lat2, lon=lon2, tipo=tipo2, status="ok_retry")
            logging.info(f"✅ OK retry ({tipo2}): {endereco} → ({lat2}, {lon2})")
        else:
            resultado.update(endereco_usado=endereco, lat=lat2, lon=lon2, tipo=tipo2, status="fora_da_regiao")
            logging.error(f"❌ Fora da região mesmo no retry ({tipo2}): {endereco} → ({lat2}, {lon2})")
    else:
        resultado.update(endereco_usado=endereco, tipo="sem_resultado", status="nao_encontrado")
        logging.error(f"❌ Não encontrado mesmo no retry: {endereco}")

    return resultado





# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

async def main():
    # Lê o CSV de entrada
    df = pd.read_csv(ARQUIVO_IN, sep=SEP, encoding="utf-8")

    # cria um df com a COLUNA_ENDERECO como indice
    df_indexado = df.set_index(COLUNA_ENDERECO)

    #enderecos = df[COLUNA_ENDERECO].iloc[EXEC_RANGE[0]:EXEC_RANGE[1]].tolist()
    enderecos = df[COLUNA_ENDERECO].iloc[EXEC_RANGE[0]:EXEC_RANGE[1]].drop_duplicates().tolist()

    logging.info(f"Total de endereços a processar: {len(enderecos)}")

    resultados = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            ),
            viewport={"width": 1280, "height": 720},
            locale="pt-BR",
        )
        page = await context.new_page()

        # Aplica stealth para reduzir detecção de bot
        stealth = Stealth()
        await stealth.apply_stealth_async(page)

        for i, endereco in enumerate(enderecos):
            logging.info(f"[{i+1}/{len(enderecos)}] Processando: {endereco}")
            empresa = df_indexado.loc[[endereco]][COLUNA_EMPRESA].iloc[0]   #pega a primeira empresa que usa o endereco da parada atual
            endereco_usado = endereco
            try:
                endereco_usado = endereco + D_SUFIXO[empresa]
            except KeyError:
                pass
            resultado = await geocodificar_endereco(page, str(endereco),str(endereco_usado))
            resultados.append(resultado)
            with open(ARQUIVO_OUT_TMP, "a", encoding="utf-8") as f:
                f.write(f"{i+1}/{len(enderecos)};{resultado['endereco_original']};{resultado['endereco_usado']};{resultado['lat']};{resultado['lon']};{resultado['tipo']};{resultado['status']} \n")
            await asyncio.sleep(PAUSA_ENTRE_REQ)

        await browser.close()

    # Salva resultado
    df_resultado = pd.DataFrame(resultados)
    df_resultado.to_csv(ARQUIVO_OUT, index=False, encoding="utf-8", sep=SEP)
    logging.info(f"Resultado salvo em: {ARQUIVO_OUT}")

    # Resumo no console
    total = len(df_resultado)
    ok      = df_resultado["status"].isin(["ok", "ok_retry"]).sum()
    fora    = (df_resultado["status"] == "fora_da_regiao").sum()
    nao_enc = (df_resultado["status"] == "nao_encontrado").sum()
    unicos     = (df_resultado["tipo"] == "lugar_unico").sum()
    transporte = (df_resultado["tipo"] == "transporte_da_lista").sum()
    listas     = (df_resultado["tipo"] == "primeiro_da_lista").sum()
    zoom       = (df_resultado["tipo"] == "centroide_zoom").sum()
    print(f"\n{'='*50}")
    print(f"Resumo final:")
    print(f"  Total processado           : {total}")
    print(f"  Encontrados (OK)           : {ok}")
    print(f"    → lugar único            : {unicos}")
    print(f"    → transporte na lista ✅  : {transporte}")
    print(f"    → 1º da lista            : {listas}")
    print(f"    → centroide zoom ⚠️       : {zoom}  (menos confiável)")
    print(f"  Fora da região             : {fora}")
    print(f"  Não encontrados            : {nao_enc}")
    print(f"{'='*50}")


if __name__ == "__main__":
    asyncio.run(main())
