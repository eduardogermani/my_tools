import re
# Texto de exemplo
arqent = r"D:\DATA\OneDrive\Git\Python\Regex\exemplo1\entrada.txt"
arqsai = r"D:\DATA\OneDrive\Git\Python\Regex\exemplo1\saida.txt"

# Expressão regular
#regex = r'^(([^-]*-){1}[^-]*)-\s*(?:.*?\b(Duplicação|Faixas)\b.*?km\s*([\d,]+)\s*km\s*ao\s*km\s*([\d,]+))$'
regex = r'^(.+) - .+(Duplicação|Faixas).+km\s*(\d+,?\d+).+km\s*(\d+,?\d+)'
with open(arqsai,"w") as sai:
    with open(arqent,"r", encoding="utf-8") as ent:
        for texto in ent:
            print(texto)
            # Aplicar a regex
            match = re.match(regex, texto)
            if match:
                parte_inicial = match.group(1).strip('-')
                palavra_chave = match.group(2)
                km1 = match.group(3)
                km2 = match.group(4)
                sai.write(texto.strip('\n')+";"+parte_inicial+";"+palavra_chave+";"+km1+";"+km2+"\n")
                #print(f"Parte inicial antes do segundo hífen: {parte_inicial}")
                #print(f"Palavra chave: {palavra_chave}")
                #print(f"Primeiro km: {km1}")
                #print(f"Segundo km: {km2}")
            else:
                print("Não foi possível encontrar uma correspondência.")
