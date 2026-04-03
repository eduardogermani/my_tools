'''
Renomeia algumas linhas especificadas no dicionario

Este e um exemplo de script que pode ser rodado do notebook do Emme'''

# inicializacao
import inro.modeller as _m
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

# linhas a serem renomeadas (nome atual:nome novo)
renomeia={"L01-JAB/TUC":"L01-JAB_TUC",
"L01-TUC/JAB":"L01-TUC_JAB",
"L02-VMD/VPT":"L02-VMD_VPT",
"L02-VPT/VMD":"L02-VPT_VMD",
"L03-BFU/ITQ":"L03-BFU_ITQ",
"L03-ITQ/BFU":"L03-ITQ_BFU",
"L04-BUT/LUZ":"L04-BUT_LUZ",
"L04-LUZ/BUT":"L04-LUZ_BUT",
"L09-GRA/OSA":"L09-GRA_OSA",
"L09-OSA/GRA":"L09-OSA_GRA"}

# tarefa
'''Corre as linhas e as renomeia'''
network = scenarioTGT.get_network()

for lineid in renomeia:
    line = network.transit_line(lineid)
    if line:
        line.id = renomeia[lineid]
        print "linha ",lineid, "renomeada para ",renomeia[lineid]
       
scenarioTGT.publish_network(network)
