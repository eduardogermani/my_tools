'''Este e um exemplo de script que pode ser rodado do notebook do Emme'''

# inicializacao
import inro.modeller as _m
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

# tarefa
'''Aqui exclui os centroides deixando apenas 2 na rede - para rodar mais rapido e ver os caminhos entre eles'''
network = scenarioTGT.get_network()
for centroide in network.centroids():
    print(centroide.id)
    if centroide.id not in ("1", "85"):
        network.delete_node(centroide.id, cascade=True)
scenarioTGT.publish_network(network)
