'''Script para retirar as torres de transferencia tarifaria da rede da RMBH

  Deve ser usado no Notebook do Emme
'''

# inicializacao
import inro.modeller as _m
modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

#numeracao dos nos da camada de baixo (viario+conectores)   viario < num_no_inf    e    viario >= num_no_sup
num_no_inf = 10_000
num_no_sup = 700_000

network = scenarioTGT.get_network()

#Modifica itinerários das linhas de TC para que nao passam por torres
for m_line in network.transit_lines():
    #checa se a linha usa torre:
    b_usatorre = False
    new_itin = []
    last_valid_node = 0
    for itin_no in m_line.itinerary():
        if (itin_no.number >= num_no_inf) and (itin_no.number < num_no_sup):
            b_usatorre = True
        else:
            if itin_no.number != last_valid_node:
                new_itin.append(itin_no.number)
                last_valid_node = itin_no.number

    # caso afirmativo:
    if b_usatorre:
        #duplica linha para guardar atributos de segmento
        nome_original = m_line.id
        vehicleId_original = m_line.vehicle.number
        bk_line = network.copy_transit_line(nome_original, "@@@tmp")
        
        #apaga linha original
        network.delete_transit_line(nome_original)
        
        #cria linha nova
        new_line = network.create_transit_line(nome_original, vehicleId_original, new_itin)
    
        #copia atributos da linha original
        for att_name in network.attributes('TRANSIT_LINE'):
                            new_line[att_name] = bk_line[att_name]

        for seg in new_line.segments(include_hidden=True):
            bk_segid = seg.id.replace(new_line.id,bk_line.id)
            for bk_seg in bk_line.segments(include_hidden=True):
                if bk_seg.id == bk_segid:
                    for att_name in network.attributes('TRANSIT_SEGMENT'):
                        seg[att_name] = bk_seg[att_name]

        #apaga linha bakup
        network.delete_transit_line(bk_line.id)

#Apaga nos e links das torres e conexoes
for nodeatu in network.nodes():
    if (nodeatu.number >= num_no_inf) and (nodeatu.number < num_no_sup):
        network.delete_node(nodeatu.id, cascade=True)

scenarioTGT.publish_network(network)
