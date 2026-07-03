import pandas as pd

filein = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ACCO_02_ET_TIC_Sorocaba\TEC\Emme\shap_cenario_80000\Scenario_80000\Coordenada_estacoes_uniao_emme_nodes.csv"
fileout = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ACCO_02_ET_TIC_Sorocaba\TEC\Emme\shap_cenario_80000\Scenario_80000\Coordenada_estacoes_uniao_emme_nodes_EMME.in"

df = pd.read_csv(filein, sep=",", encoding="utf-8")

def formatar_linha(linha, largura=74):
    if len(linha) <= largura:
        return linha
    
    # Encontra posições dos delimitadores "@" e ";" para quebrar sem dividir texto
    partes = []
    atual = ""
    
    for char in linha:
        atual += char
        if char==" " and len(atual) >= largura:
            partes.append(atual)
            atual = " "
    
    if atual:
        partes.append(atual)
    
    return '\n'.join(partes)

df_sorted = df.sort_values(['nome_empre', 'nome_linha', 'Seq'])

linhas = []

for seq_num, ((nome_emp, nome_linha), grupo) in enumerate(df_sorted.groupby(['nome_empre', 'nome_linha'], sort=False), start=1):
    ids = list(dict.fromkeys(grupo['ID'].astype(str)))
    str_empr_linha = f"{nome_emp}@{nome_linha}"[:50]
    ids_str = ' '+' '.join(ids)
    linha = f'a "LL{seq_num}" b 1 6.0 15 "{str_empr_linha}" 0 0 0\n path=yes ttf=1\n'+formatar_linha(ids_str)+'\n'
    #itin = formatar_linha(ids_str)
    #linha.append(itin)
    #linhas.append(formatar_linha(linha))
    linhas.append(linha)

with open(fileout, 'w', encoding='utf-8') as f:
    f.write('t lines\n')
    f.write(''.join(linhas))

print(f"{len(linhas)} linhas geradas.")



