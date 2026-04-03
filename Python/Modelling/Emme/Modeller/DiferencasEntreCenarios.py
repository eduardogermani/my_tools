#!/usr/bin/python2.7
# -*- coding: cp1252 -*-

# Script para Ler o arquivo de saida do Path Details e analisa-lo, gerando arquivo de saída com as cadeias de modos e #passageiros
#
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
# by Eduardo Germani

import inro.modeller as _m
import inro.emme.database.emmebank as _emmebank
import traceback as _traceback

def format_number(num):
    res=""
    if isinstance(num, float):
        res= f"{num:.4f}"
    else:
        res= f"{num}"
    if res[-5:] == ".0000":
        res = res[:-5]
    return res

class DiferencasEntreCenarios(_m.Tool()):
    scenarioREF = _m.Attribute(object)
    scenarioTGT = _m.Attribute(object)
    atributos = _m.Attribute(str)
    arqsai = _m.Attribute(str)
    tool_run_msg = ""
    #database_path = _m.emmebank.Emmebank.path


    def page(self):
        database_path = str(_emmebank.Emmebank.path)
        pb = _m.ToolPageBuilder(self, title="Diferencas entre cenarios",
                     description="Gera arquivo com as diferencas a se aplicar ao cenario referencial para torna-lo igual ao cenario alvo",
                     branding_text="Ferramenta do Modeller")
        pb.add_select_scenario(
            tool_attribute_name="scenarioREF",
            title="Selecione o cenario de Referencia",
            note="Este cenario nao sera alterado")
        pb.add_select_scenario(
            tool_attribute_name="scenarioTGT",
            title="Selecione o cenario com as alteracoes",
            note="Este cenario nao sera alterado")
        pb.add_text_box(
            tool_attribute_name="atributos",size=5,
            title="Defina a lista de atributos extra de link",
            note="separados por virgula", multi_line=True)
        pb.add_select_file(tool_attribute_name="arqsai", 
            window_type="save_file", 
            file_filter="*",
            start_path=database_path,
            title='Arquivo de saida diferencas',
            note='Arquivo texto')

        return pb.render()

    def run(self):
        self.tool_run_msg = "Rodando ferramenta"
        self(self.scenarioREF, self.scenarioTGT, self.arqsai, self.atributos)
        self.tool_run_msg = _m.PageBuilder.format_info(
        "Ferramenta rodada com sucesso!")
    @_m.logbook_trace(name="Ferramenta customizada", save_arguments=True)

    def __call__(self, scenarioREF, scenarioTGT, arqsai, atributos):    # e' chamado por um script ou outra tool
        modeller = _m.Modeller()
        emmebank = modeller.emmebank

        scenREF = emmebank.scenario(scenarioREF)
        scenTGT = emmebank.scenario(scenarioTGT)
        redeREF = scenREF.get_network()
        redeTGT = scenTGT.get_network()

        n_atributos_padrao = ["x","y","data1","data2", "data3"]
        d_n_atributos={"x":"xi", "y":"yi", "data1":"ui1", "data2":"ui2", "data3":"ui3"}
        n_atributos_tot = n_atributos_padrao

        l_atributos_padrao = ["length", "modes", "type", "num_lanes", "volume_delay_func", "data1", "data2", "data3"]
        d_l_atributos={"length":"length", "modes":"modes", "type":"type", "num_lanes":"lanes", "volume_delay_func":"vdf", "data1":"ul1", "data2":"ul2", "data3":"ul3"}
        l_atributos_tot = l_atributos_padrao

        with open(arqsai, 'w') as f:
            f.write("c Cenario de referencia:     "+scenREF.id+"\n")
            f.write("c Cenario com as diferencas: "+scenTGT.id+"\n")
            f.write("c Atributos: "+",".join(l_atributos_tot)+"\n")

            #NODES
            f.write("t nodes\n")

            for nodeTGT in redeTGT.nodes():
                nodeREF = redeREF.node(nodeTGT.id)
                comparacao = ""
                aoum = "m"
                if nodeREF:
                    for atrib in n_atributos_tot:
                        if nodeTGT[atrib] != nodeREF[atrib]:
                            comparacao += " "+d_n_atributos[atrib]+"="+format_number(nodeTGT[atrib])
                else:
                    aoum = "a"
                    for atrib in n_atributos_tot:
                        comparacao += " "+d_n_atributos[atrib]+"="+format_number(nodeTGT[atrib]) #f"{linkTGT[atrib]:.4f}" #+str(linkTGT[atrib])
                if comparacao:
                    f.write(aoum+" "+str(nodeTGT.id)+" "+comparacao+"\n")

            for nodeREF in redeREF.nodes():
                nodeTGT = redeTGT.node(nodeREF.id)
                if not nodeTGT:
                    f.write("d "+str(nodeREF.id)+"\n")

            #LINKS
            f.write("t links\n")

            for linkTGT in redeTGT.links():
                linkREF = redeREF.link(linkTGT.i_node, linkTGT.j_node)
                comparacao = ""
                aoum = "m"
                if linkREF:
                    for atrib in l_atributos_tot:
                        if atrib != "modes":
                            if linkTGT[atrib] != linkREF[atrib]:
                                comparacao += " "+d_l_atributos[atrib]+"="+format_number(linkTGT[atrib])
                        else:
                            #if linkTGT.modes != linkREF.modes:
                                modes_as_stringsREF = sorted("".join(str(element) for element in linkREF.modes))
                                modes_as_stringsTGT = sorted("".join(str(element) for element in linkTGT.modes))
                                if modes_as_stringsREF != modes_as_stringsTGT:
                                    modes_as_strings = "".join(str(element) for element in linkTGT.modes)
                                    comparacao += " "+d_l_atributos[atrib]+"="+modes_as_strings
                else:
                    aoum = "a"
                    for atrib in l_atributos_tot:
                        if atrib!="modes":
                            #comparacao += " "+d_l_atributos[atrib]+"="+format_number(linkTGT[atrib])    #muito verboso, pode fazer a linha ter mais de 80 caracteres 
                            comparacao += " "+format_number(linkTGT[atrib])     #mais enxuto
                        else:
                            modes_as_strings = "".join(str(element) for element in linkTGT.modes)
                            #comparacao += " "+d_l_atributos[atrib]+"="+modes_as_strings
                            comparacao += " "+modes_as_strings
                if comparacao:
                    f.write(aoum+" "+str(linkTGT.i_node)+" "+str(linkTGT.j_node)+comparacao+"\n")

            for linkREF in redeREF.links():
                linkTGT = redeTGT.link(linkREF.i_node, linkREF.j_node)
                if not linkTGT:
                    f.write("d "+str(linkREF.i_node)+" "+str(linkREF.j_node)+"\n")

