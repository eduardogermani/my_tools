#!/usr/bin/python2.7
# -*- coding: cp1252 -*-

# Script para renumeracao de nos da rede
#
#Lê um arquivo texto no formato noatual,nonovo e renumera os nos indicados. Importante, o noatual deve existir e o nonovo nao pode existir
# exemplo 150,1225
#         151,1246
#           .   .
#           .   .
#           .   .
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#
import inro.modeller as _m
import csv

class RenumeraNos(_m.Tool()):
    scenarioORG = _m.Attribute(_m.InstanceType)
    scenarioREN = _m.Attribute(int)
    arqcorresp = _m.Attribute(unicode)

    def page(self):      # define a interface grafica
        pb = _m.ToolPageBuilder(self)
        pb.title="Renumeracao de Nos"

        pb.add_select_scenario(
            tool_attribute_name="scenarioORG",
            title="Selecione o cenario de origem",
            note="Este cenario sera duplicado e nao tera a rede alterada")

        pb.add_text_box(tool_attribute_name="scenarioREN",size=5,
            title="Defina o cenario de destino",
            note="Este cenario sera a copia com os nos renumerados", multi_line=False)

        pb.add_select_file(tool_attribute_name="arqcorresp", 
            window_type="file", 
            file_filter="*",
            start_path="c:/",
            title='Arquivo de correspondencia de numero de no',
            note='Arquivo csv')
        return pb.render()

    def run(self):    # executa qdo o botao Run e pressionado
        self.tool_run_msg = "Rodando ferramenta"
        self(self.scenarioORG, self.scenarioREN, self.arqcorresp)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Ferramenta rodada com sucesso.")
    @_m.logbook_trace(name="Ferramenta customizada", save_arguments=True)

    def __call__(self,scenarioORG,scenarioREN,arqcorresp):    # e' chamado por um script ou outra tool
        modeller = _m.Modeller()
        emmebank = modeller.emmebank

        # abre arquivo de correspondencias
        with open(arqcorresp) as pscfile:
            reader = csv.reader(pscfile)
            correl_nos = dict(reader) 

        #correl_nos = {  443005:443000, 
        #                62527:443001}

        print correl_nos
        # Copia cenario que tera nos renumerados
        copy_scen = modeller.tool("inro.emme.data.scenario.copy_scenario")
        scenarioTGT = copy_scen(from_scenario=scenarioORG,
                      scenario_id=scenarioREN,
                      scenario_title="Copia com nos renumerados do cenario "+scenarioORG.id,
                      overwrite=True)

        # Carrega a rede na memoria
        network = scenarioTGT.get_network()

        # Renumerar os nos
        for noatu in correl_nos:
            print "noatu: ", noatu
            #verificar se o no existe
            if network.node(int(noatu)):
                no = network.node(int(noatu))
                print "seg: ",correl_nos[noatu]
                #verificar se o no futuro nao existe
                if not network.node(int(correl_nos[noatu])):
                    #renumerar o no
                    no.number = int(correl_nos[noatu])
                else:
                    print "o no futuro ja existe: ",correl_nos[int(noatu)]
            else:
                print "o no indicado como existente nao existe: ", int(noatu)

        scenarioTGT.publish_network(network)
