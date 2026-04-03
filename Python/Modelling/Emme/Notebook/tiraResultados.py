# inicializacao
import inro.modeller as _m

modeller = _m.Modeller()
emmebank = modeller.emmebank
#scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

with open(r"C:\Users\egerm\OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA\Área de Trabalho\tmp\Logistico\Rede_Logistico\Rede_Logistico - Sem Ponte\Database\saidaLogisticoL6.txt","w") as fileout:
    for scen_atu in emmebank.scenarios():
        fileout.write(scen_atu.id + ": " +scen_atu.title+"\n")
        network = scen_atu.get_network()
        for link in network.links():
            if 600<link["@ponto"]<700:
                fileout.write(link.id+";"+str(0)+";"+str(link["@ponto"])+";"+str(link["@conc"])+";"+str(link["@rod"])+";"+str(link.auto_volume)+"\n")
                