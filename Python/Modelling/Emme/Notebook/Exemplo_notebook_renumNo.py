'''Este e um exemplo de script que pode ser rodado do notebook do Emme'''

# inicializacao
import inro.modeller as _m
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

# tarefa
'''Renumera 3 nos da rede'''
network = scenarioTGT.get_network()

network.node("1").number = 2050
network.node("247").number = 2051
network.node("250").number = 2052
scenarioTGT.publish_network(network)
