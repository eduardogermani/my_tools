'''Lê arquivo csv e popula conetúdo das matrizes do banco do Emme
'''

# inicializacao
import inro.modeller as _m
import csv
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

mat_cab={}
mat_data={}

#enche dicionario com matrizes e dados
for mat in emmebank.matrices():
    mat_cab[mat.id]=mat
    mat_data[mat.id]=mat.get_data(scenarioTGT)
    #mat_data[mat.id].set(1,1,0)
    
#Le o csv e enche valores das matrizes
with open('C:/Users/eduardo.germani/Desktop/BIDS_01/Tec/Tabelas/EPL/Matrizes_OD_Carga.txt') as csvfile:
    reader = csv.DictReader(csvfile, delimiter=';')
    for row in reader:
        #print row
        for i in mat_data:
            #print i
            #print mat_data[i]
            #print row['FROMZONENO'],row['TOZONENO'],row[i]
            mat_data[i].set(int(row['FROMZONENO']),int(row['TOZONENO']),float(row[i]))

#salva as matrizes no banco
for mat in mat_cab:
    mat_cab[mat].set_data(mat_data[mat],scenarioTGT)