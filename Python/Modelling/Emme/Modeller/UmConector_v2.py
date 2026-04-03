#!/usr/bin/python2.7
# -*- coding: cp1252 -*-

import inro.modeller as _m

class UmConector(_m.Tool()):
'''Script para deixar apenas um conexao de centroide ativa para o modo pedestre, so mexe nos conectores marcados com @lapaga==1
Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme'''
    scenarioORG = _m.Attribute(_m.InstanceType)
    scenarioDST = _m.Attribute(int)

    def page(self):      # define a interface grafica
        pb = _m.ToolPageBuilder(self)
        pb.title="Deixa apenas um conector ativo para o modo pedestre"

        pb.add_select_scenario(
            tool_attribute_name="scenarioORG",
            title="Selecione o cenario de origem",
            note="Este cenario sera duplicado e nao tera a rede alterada")

        pb.add_text_box(tool_attribute_name="scenarioDST",size=5,
            title="Defina o cenario de destino",
            note="Este cenario sera a copia com os conectores alterados", multi_line=False)

        return pb.render()

    def run(self):    # executa qdo o botao Run e pressionado
        self.tool_run_msg = "Rodando ferramenta"
        self(self.scenarioORG, self.scenarioDST)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Ferramenta rodada com sucesso.")
    @_m.logbook_trace(name="Ferramenta customizada", save_arguments=True)

    def __call__(self,scenarioORG,scenarioDST):    # e' chamado por um script ou outra tool
        modeller = _m.Modeller()
        emmebank = modeller.emmebank

        # Copia cenario que tera nos renumerados
        copy_scen = modeller.tool("inro.emme.data.scenario.copy_scenario")
        scenarioTGT = copy_scen(from_scenario=scenarioORG,
                      scenario_id=scenarioDST,
                      scenario_title="Copia com nos renumerados do cenario "+scenarioORG.id,
                      overwrite=True)


        # Carrega a rede na memoria
        network = scenarioTGT.get_network()

        #Permite modo p apenas em um conector de cada centroide
        for centroide in network.centroids():
            primeiro=True
            for conector in centroide.incoming_links():
                if (network.mode('p') in conector.modes) and (conector["@lapaga"]==1):
                    if primeiro:
                        primeiro = False
                    else:
                        conector.modes -= set([network.mode('p')])
            primeiro=True
            for conector in centroide.outgoing_links():
                if network.mode('p') in conector.modes:
                    if primeiro:
                        primeiro = False
                    else:
                        conector.modes -= set([network.mode('p')])

        scenarioTGT.publish_network(network)
