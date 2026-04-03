'''Este e um exemplo de script que pode ser rodado do notebook do Emme'''

# inicializacao
import inro.modeller as _m
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

# tarefa
'''Apaga nos com @isel==1'''
network = scenarioTGT.get_network()
for nodeatu in network.nodes():
    if nodeatu["@isel"]==1:
        network.delete_node(nodeatu.id, cascade=True)
scenarioTGT.publish_network(network)
