#!/usr/bin/python2.7
# -*- coding: cp1252 -*-

# Script para Renomear as linhas
#
#Renomeia todas as linhas do banco por um nome ddNNNN sequencial
# feito para que os nomes de linhas voltem a ter 6 digitos
# 
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#
import inro.modeller as _m

class RenomeiaLinhas(_m.Tool()):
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
            window_type="save_file", 
            file_filter="*.txt",
            start_path="c:/",
            title='Arquivo de correspondencia de nome anterior e novo da linha',
            note='Arquivo TXT')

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

        # Copia cenario que tera nos renumerados
        copy_scen = modeller.tool("inro.emme.data.scenario.copy_scenario")
        scenarioTGT = copy_scen(from_scenario=scenarioORG,
                      scenario_id=scenarioREN,
                      scenario_title="Copia com nos renumerados do cenario "+scenarioORG.id,
                      overwrite=True)

        # Carrega a rede na memoria
        network = scenarioTGT.get_network()

        # Renomaia linhas
        arqsai=open(arqcorresp, "w")
        contador=1
        for line in network.transit_lines():
            novoid="dd"+str(contador)
            velhoid=line.id
            if not network.transit_line(novoid):
                line.id = novoid
            else:
                print("linha já existe!")
            arqsai.write(velhoid+" : "+novoid+"\n")
            contador+=1

        arqsai.close()
        scenarioTGT.publish_network(network)
