"""
Geocoding em lote usando Nominatim local (Docker)
--------------------------------------------------
Configure as variáveis na seção CONFIG abaixo e rode com:
    python geocode_nominatim.py
"""

import csv
import time
import sys
import requests
from pathlib import Path

# ══════════════════════════════════════════════════════════════════
#  CONFIG — ajuste aqui antes de rodar
# ══════════════════════════════════════════════════════════════════

INPUT_CSV   = r"D:\TTC\ProjetosAtivos\ACCO02\End2Coord\ListaDeEstacoes.csv"          # arquivo de entrada
OUTPUT_CSV  = r"D:\TTC\ProjetosAtivos\ACCO02\End2Coord\ListaDeEstacoes_coord.csv"          # arquivo de saída

NOMINATIM   = "http://localhost:8080"  # URL do Nominatim local
CIDADE      = "Sorocaba, SP, Brasil"   # complemento para melhorar a busca
DELAY       = 0.05                     # segundos entre requests (servidor local aguenta bem)
RETRIES     = 3                        # tentativas por endereço em caso de erro
TIMEOUT     = 10                       # segundos para timeout HTTP

# ══════════════════════════════════════════════════════════════════

FIELDNAMES_OUT = ["Seq", "nome_empresa", "nome_linha", "nome_estacao", "LAT", "LONG", "geocode_status"]


def geocode(address: str) -> dict:
    """Consulta o Nominatim e retorna lat/lon. Tenta com cidade primeiro, depois sem."""
    queries = [f"{address}, {CIDADE}", address]

    for query in queries:
        for attempt in range(1, RETRIES + 1):
            try:
                resp = requests.get(
                    f"{NOMINATIM}/search",
                    params={"q": query, "format": "json", "limit": 1},
                    timeout=TIMEOUT,
                    headers={"Accept-Language": "pt-BR,pt;q=0.9"},
                )
                resp.raise_for_status()
                results = resp.json()
                if results:
                    return {"lat": results[0]["lat"], "lon": results[0]["lon"], "status": "ok"}
            except requests.exceptions.Timeout:
                print(f"  [timeout] tentativa {attempt}/{RETRIES} — '{query}'")
                time.sleep(attempt * 1.0)
            except requests.exceptions.RequestException as e:
                print(f"  [erro http] tentativa {attempt}/{RETRIES} — {e}")
                time.sleep(attempt * 1.0)

    return {"lat": "", "lon": "", "status": "not_found"}


def load_already_done() -> set:
    """Retorna os Seq já processados no arquivo de saída (para retomada automática)."""
    done = set()
    if not Path(OUTPUT_CSV).exists():
        return done
    with open(OUTPUT_CSV, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row.get("geocode_status") in ("ok", "not_found"):
                done.add(row["Seq"])
    return done


def main():
    # ── Verifica conexão com o Nominatim ───────────────────────────────────
    print(f"Verificando conexão com Nominatim em {NOMINATIM} ...")
    try:
        requests.get(f"{NOMINATIM}/search", params={"q": "teste", "format": "json"}, timeout=5).raise_for_status()
        print("  OK — Nominatim respondendo.\n")
    except Exception as e:
        print(f"  ERRO: não foi possível conectar ao Nominatim: {e}")
        sys.exit(1)

    # ── Lê o CSV de entrada ────────────────────────────────────────────────
    with open(INPUT_CSV, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    total = len(rows)
    print(f"Total de endereços no arquivo: {total}")

    # ── Retomada automática ────────────────────────────────────────────────
    done_seqs = load_already_done()
    pending   = [r for r in rows if str(r["Seq"]) not in done_seqs]
    print(f"Já processados: {len(done_seqs)} | Pendentes: {len(pending)}\n")

    if not pending:
        print("Todos os endereços já foram processados!")
        return

    # ── Abre o CSV de saída em modo append ─────────────────────────────────
    file_exists = Path(OUTPUT_CSV).exists() and len(done_seqs) > 0
    out_file = open(OUTPUT_CSV, "a", newline="", encoding="utf-8")
    writer   = csv.DictWriter(out_file, fieldnames=FIELDNAMES_OUT)

    if not file_exists:
        writer.writeheader()

    # ── Loop principal ─────────────────────────────────────────────────────
    ok_count   = len(done_seqs)
    not_found  = 0
    start_time = time.time()

    for i, row in enumerate(pending, start=1):
        address = row.get("nome_estacao", "").strip()
        result  = geocode(address) if address else {"lat": "", "lon": "", "status": "empty"}

        writer.writerow({
            "Seq":            row.get("Seq", ""),
            "nome_empresa":   row.get("nome_empresa", ""),
            "nome_linha":     row.get("nome_linha", ""),
            "nome_estacao":   address,
            "LAT":            result["lat"],
            "LONG":           result["lon"],
            "geocode_status": result["status"],
        })
        out_file.flush()  # salva imediatamente a cada linha

        if result["status"] == "ok":
            ok_count += 1
        else:
            not_found += 1

        # Log de progresso a cada 50 linhas
        if i % 50 == 0 or i == len(pending):
            elapsed   = time.time() - start_time
            processed = len(done_seqs) + i
            pct       = processed / total * 100
            eta_min   = ((elapsed / i) * (len(pending) - i)) / 60 if i < len(pending) else 0
            print(
                f"[{processed:>6}/{total}] {pct:5.1f}% | "
                f"ok={ok_count}  não_encontrado={not_found} | "
                f"ETA: {eta_min:.1f} min"
            )

        time.sleep(DELAY)

    out_file.close()

    # ── Resumo final ───────────────────────────────────────────────────────
    elapsed_total = time.time() - start_time
    print("\n" + "=" * 60)
    print(f"  Concluído em {elapsed_total/60:.1f} minutos")
    print(f"  Endereços encontrados : {ok_count}")
    print(f"  Não encontrados       : {not_found}")
    print(f"  Arquivo de saída      : {OUTPUT_CSV}")
    print("=" * 60)

    if not_found > 0:
        print(f"\nDica: filtre geocode_status='not_found' no CSV para revisar os {not_found} endereços problemáticos.")


if __name__ == "__main__":
    main()