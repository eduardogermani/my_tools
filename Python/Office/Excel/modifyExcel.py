'''Abre todos os arquivos excel de uma pasta e muda o formato de datahora de uma célula especifica na aba "Header" e uma coluna especifica na aba "Data" para "aaaa-mm-dd hh:mm:ss"'''

import xlwings as xw
from glob import glob
from time import sleep

#filePath = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\BancosFinaisParaGISportal\TPC\lablixo\Parking_counts_TPCI003.xlsx"

main_folder = 'D:/DATA/TTC Engenharia/ET - Equipe - General/QFMP_01/TEC/Surveys/BancosFinaisParaGISportal/TPC/lablixo'
arquivos = arquivos = glob(main_folder+'/**/*.xlsx',recursive=True)

for arq in arquivos:
    print(arq)
    wb = xw.Book(arq)
    app=xw.apps.active
    #sheet = wb.sheets['Data']

    wb.sheets['Header']['D2'].number_format = "aaaa-mm-dd hh:mm:ss"
    wb.sheets['Data']['A2'].expand('down').number_format = "aaaa-mm-dd hh:mm:ss"

    wb.save()
    #wb.close()
    app.quit()
    #se nao der um tempo ele da problema quando for abrir o proximo
    sleep(5)  
