#encoding: utf-8

import re
import pandas as pd

def whitespace_remover(dataframe):
    # iterating over the columns
    for i in dataframe.columns:
        # checking datatype of each columns
        if dataframe[i].dtype == 'object':
            # applying strip function on column
            dataframe[i] = dataframe[i].map(str.strip)
        else:
            # if condn. is False then it will do nothing.
            pass

#file_ = open(r"C:\Users\egerm\Downloads\Fornecedores - Amec_Small.txt", "r")
file_ = open(r"C:\Users\egerm\Downloads\Fornecedores - Amec.txt", "r")
fileout = r"C:\Users\egerm\Downloads\Fornecedores - Amec_out.csv"

filein = file_.read()

regex = re.compile(r'CODIGO:\s+(\d+)\s+NOME:\s+([^\n]+)\s+APELIDO:\s+([^\n]+)\s+PERSONALIDADE:\s+([^\n]+)\s+CNPJ/CPF:\s+([\d./-]+)\s+AGRUP\.ESTATISTICOS:\s+([^\n]+)\s+VENDEDOR/REPRES\.:\s+([^\n]+)\s+ENDERECO\s+:\s+([^\n]+)\s+BAIRRO\s+:\s+([^\n]+)\s+MUNICIPIO:\s+([^\n]+)\s+TELEFONE\s+:\s+([^\n]+)\s+CONTATOS\s+:\s+([^\n]+)')

df = pd.DataFrame(regex.findall(filein), columns=['CODIGO', 'NOME', 'APELIDO', 'PERSONALIDADE', 'CNPJ_CPF', 'AGRUP_ESTAT', 'VENDEDOR', 'ENDERECO', 'BAIRRO', 'MUNICIPIO', 'TELEFONE', 'CONTATOS'])

whitespace_remover(df)

df.to_csv(fileout, sep=';', index=None)
