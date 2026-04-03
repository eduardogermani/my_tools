'''Script que le os arquivos csv da pasta que sao matrizes traversal da ferrovia no formato do Emme e elimina as linhas que a origem é uma saída e o destino é uma entrada.
    As entradas estão marcadas com final 0 e as saidas com final 5'''

from glob import glob 
from tqdm import tqdm

folder_matrizes = r"D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes"

arquivos = arquivos = glob(folder_matrizes+'/*.csv',recursive=False)

tqdm_files=tqdm(arquivos)
for arq in tqdm_files:
    arq_out = arq[:-4]+'a.csv'
    with open(arq_out,'w') as fileout:
        with open (arq,'r') as filein:
            tqdm_lines=tqdm(filein)
            for line in tqdm_lines:
                if line[:1] != " " or (line.split(',')[0][-1:] == "0" and line.split(',')[1][-1:] == "5"):
                    fileout.write(line)
