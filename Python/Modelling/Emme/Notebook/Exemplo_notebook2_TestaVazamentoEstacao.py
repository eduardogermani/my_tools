'''Este e um exemplo de script que pode ser rodado do notebook do Emme'''

# inicializacao
import inro.modeller as _m
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

# tarefa
'''Verifica transferencias dentro das estacoes, se o caminho direto nao e´ maior que caminhos compostos.'''
network = scenarioTGT.get_network()

for link in network.links():
    if link.type==101 or link.type==201:
        noi=link.i_node
        noj=link.j_node
        cateto1=[]
        cateto2=[]
        for link_i in noi.outgoing_links():
            if link_i.type==101 or link_i.type==201:
                cateto1.append(link_i.j_node.id)
        for link_j in noj.incoming_links():
            if link_j.type==101 or link_j.type==201:
                cateto2.append(link_j.i_node.id)
        vertices=list(set(cateto1).intersection(set(cateto2)))
        for vertice in vertices:
            ext_alt = network.link(noi.id,vertice).length + network.link(vertice,noj.id).length
            if link.length > ext_alt:
                print "Problema detectado no link ", link.id
       

    

#scenarioTGT.publish_network(network)
