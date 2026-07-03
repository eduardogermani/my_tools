#!/usr/bin/env python3
"""
Lê todos os arquivos network builds .ems de uma pasta, remove os subitens de
"child_commands" (dentro de itens do "command_history" cuja
"description" seja "Paste link attributes") que tenham:
    - "command": "set_attribute"
    - "parameters"->"attribute_name" começando com "@"

Salva o resultado (mesmo se nada for alterado) com o prefixo "alt_"
na mesma pasta (ou em uma pasta de saída, se informada).

Uso:
    python process_ems.py <pasta_entrada> [pasta_saida]

Se "pasta_saida" não for informada, os arquivos alt_*.ems serão
salvos na própria pasta de entrada.
"""

import json
import os
import sys


def deve_remover(item: dict) -> bool:
    """Retorna True se o item de child_commands deve ser removido."""
    if not isinstance(item, dict):
        return False

    if item.get("command") != "set_attribute":
        return False

    attribute_name = item.get("parameters", {}).get("attribute_name", "")
    if not isinstance(attribute_name, str):
        return False

    return attribute_name.startswith("@")


def processar_command_history(command_history: list) -> tuple[list, int]:
    """Percorre o command_history e remove os subitens indicados.

    Retorna o novo command_history e a quantidade de itens removidos.
    """
    total_removidos = 0

    for item in command_history:
        if not isinstance(item, dict):
            continue

        if item.get("description") != "Paste link attributes":
            continue

        child_commands = item.get("child_commands")
        if not isinstance(child_commands, list):
            continue

        novos_child_commands = [
            c for c in child_commands if not deve_remover(c)
        ]

        total_removidos += len(child_commands) - len(novos_child_commands)
        item["child_commands"] = novos_child_commands

    return command_history, total_removidos


def processar_arquivo(caminho_entrada: str, caminho_saida: str) -> None:
    with open(caminho_entrada, "r", encoding="utf-8") as f:
        dados = json.load(f)

    command_history = dados.get("command_history", [])
    if not isinstance(command_history, list):
        print(f"  [aviso] 'command_history' não encontrado ou inválido em "
              f"{os.path.basename(caminho_entrada)}; copiando sem alterações.")
    else:
        _, removidos = processar_command_history(command_history)
        print(f"  {os.path.basename(caminho_entrada)}: "
              f"{removidos} subitem(ns) removido(s).")

    with open(caminho_saida, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def main():
    if len(sys.argv) < 2:
        print("Uso: python process_ems.py <pasta_entrada> [pasta_saida]")
        sys.exit(1)

    pasta_entrada = sys.argv[1]
    pasta_saida = sys.argv[2] if len(sys.argv) > 2 else pasta_entrada

    if not os.path.isdir(pasta_entrada):
        print(f"Erro: '{pasta_entrada}' não é uma pasta válida.")
        sys.exit(1)

    os.makedirs(pasta_saida, exist_ok=True)

    arquivos_ems = [
        f for f in os.listdir(pasta_entrada)
        if f.lower().endswith(".ems")
    ]

    if not arquivos_ems:
        print(f"Nenhum arquivo .ems encontrado em '{pasta_entrada}'.")
        return

    print(f"Encontrado(s) {len(arquivos_ems)} arquivo(s) .ems. Processando...")

    for nome_arquivo in arquivos_ems:
        caminho_entrada = os.path.join(pasta_entrada, nome_arquivo)
        caminho_saida = os.path.join(pasta_saida, f"alt_{nome_arquivo}")
        try:
            processar_arquivo(caminho_entrada, caminho_saida)
        except json.JSONDecodeError as e:
            print(f"  [erro] Não foi possível ler '{nome_arquivo}' como JSON: {e}")
        except Exception as e:
            print(f"  [erro] Falha ao processar '{nome_arquivo}': {e}")

    print("Concluído.")


if __name__ == "__main__":
    main()
