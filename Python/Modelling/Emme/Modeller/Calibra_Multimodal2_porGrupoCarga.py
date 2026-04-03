#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
#
# Script para gerar arquivo CSV com comparativo dos volumes de calibracao da rede mulimodal
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#

import inro.modeller as _m
import inro.emme.database.emmebank as _emmebank
import json as _json

class CalibraMM(_m.Tool()):
    arqsai = _m.Attribute(str)

    def page(self):
        database_path = str(_emmebank.Emmebank.path)
        pb = _m.ToolPageBuilder(self, title="Gera arquivo com totais das matrizes",
                     description="Este script gera arquivo totmat.csv com totais das matrizes do banco. Aperte Ctrl+k para ver progrersso",
                     branding_text="TTC")

        pb.add_select_file(tool_attribute_name="arqsai", 
            window_type="save_file", 
            file_filter="*",
            start_path=database_path,
            title='Arquivo de saida com a comparacao',
            note='Arquivo texto')

        return pb.render()
    @_m.logbook_trace(name="Ferramenta Calibra Multimodal", save_arguments=True)

    def run(self):
        self.tool_run_msg = "Rodando ferramenta"
        self(self.arqsai)
        self.tool_run_msg = _m.PageBuilder.format_info(
        "Ferramenta Calibra Multimodal rodada com sucesso!")

    def to_snapshot(self):
        # the list of Attributes as a Python dictionary
        snapshot = {}
        '''    "string_input": self.string_input,
            "int_input": self.int_input,
            # serialize the scenario as the scenario ID (a string)
            "scenario_input": self.scenario_input.id
        }'''
        # Return a JSON string version of the dictionary
        return _json.dumps(snapshot)
        #return True

    def from_snapshot(self, snapshot):
        # Convert the JSON string back to a Python dictionary
        #       snapshot = _json.loads(snapshot)
        #self.string_input = snapshot["string_input"]
        #self.int_input = snapshot["int_input"]
        pass
        # De-serialize the stored scenario ID
        # that is, lookup the scenario from the emmebank using
        # the stored scenario ID
        #       emmebank = _m.Modeller().emmebank
        #       self.scenario_input = emmebank.scenario(snapshot["scenario_input"])

    def __call__(self, arqsai):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioatu = _m.Modeller().scenario
        
        # INICIO
        csv_sep=";"
        redeatu = scenarioatu.get_network()
        d_ferrovias = {}
        d_vol_portos = {}

        #so para garantir que esta atualizado, recalculo o ui1 como sendo o menor tipo de link com quem faz conexao
        for no in redeatu.nodes():
            min_type = 999
            for link in no.incoming_links():
                if link["type"] < min_type:
                    min_type = link["type"]
            no["data1"] = min_type

        # calcula os volumes nas ferrovias e portos
        for link in redeatu.links():
            #volume nas ferrovias
            if link["type"] in (970, 972, 976, 980, 984, 992): #se for uma conexao externa com a Ferrovia
                if 600 <= link.j_node["data1"] < 700: #confirma se conecta a uma ferrovia
                    if link.j_node["data1"] in d_ferrovias:
                        #d_ferrovias[link.j_node["data1"]][0] += link["auto_volume"]
                        d_ferrovias[link.j_node["data1"]][0] = [a + b for a, b in zip(d_ferrovias[link.j_node["data1"]][0], [link["@c1"],link["@c2"],link["@c3"],link["@c4"],link["@c5"],link["@c6"]])]
                    else:
                        #d_ferrovias[link.j_node["data1"]] = [link["auto_volume"],0]
                        d_ferrovias[link.j_node["data1"]] = [[link["@c1"],link["@c2"],link["@c3"],link["@c4"],link["@c5"],link["@c6"]],[0,0,0,0,0,0]]

            #vol*km nas ferrovias
            if 600 <= link["type"] < 700:   #se e´ ferrovia
                if link["type"] in d_ferrovias:
                    #d_ferrovias[link["type"]][1] += link["auto_volume"]*link["length"]
                    d_ferrovias[link["type"]][1] = [a + b for a, b in zip(d_ferrovias[link["type"]][1], [link["@c1"]*link["length"],link["@c2"]*link["length"],link["@c3"]*link["length"],link["@c4"]*link["length"],link["@c5"]*link["length"],link["@c6"]*link["length"]])]
                else:
                    #d_ferrovias[link["type"]] = [[0,0,0,0,0,0],[link["@c1"]*link["length"],link["@c2"]*link["length"],link["@c3"]*link["length"],link["@c4"]*link["length"],link["@c5"]*link["length"],link["@c6"]*link["length"]]]
                    d_ferrovias[link["type"]] = [[0,0,0,0,0,0],[link["@c1"]*link["length"],link["@c2"]*link["length"],link["@c3"]*link["length"],link["@c4"]*link["length"],link["@c5"]*link["length"],link["@c6"]*link["length"]]]

            #volume nos portos - importacao
            if link["@lporto"]:
                if link["type"] in (968,973,975,977,979,981,983,985,988): #se e' exportacao
                    if link["@lporto"] in d_vol_portos:
                        #d_vol_portos[link["@lporto"]][0] += link["auto_volume"]
                        d_vol_portos[link["@lporto"]][0] = [a + b for a, b in zip(d_vol_portos[link["@lporto"]][0], [link["@c1"],link["@c2"],link["@c3"],link["@c4"],link["@c5"],link["@c6"]])]
                    else:
                        #d_vol_portos[link["@lporto"]] = [link["auto_volume"],0]
                        d_vol_portos[link["@lporto"]] = [[link["@c1"],link["@c2"],link["@c3"],link["@c4"],link["@c5"],link["@c6"]],[0,0,0,0,0,0]]
                elif link["type"] in (969,974,976,978,980,982,984,986,987): #se e' importacao
                    if link["@lporto"] in d_vol_portos:
                        #d_vol_portos[link["@lporto"]][1] += link["auto_volume"]
                        d_vol_portos[link["@lporto"]][1] = [a + b for a, b in zip(d_vol_portos[link["@lporto"]][1], [link["@c1"],link["@c2"],link["@c3"],link["@c4"],link["@c5"],link["@c6"]])]
                    else:
                        #d_vol_portos[link["@lporto"]] = [0,link["auto_volume"]]
                        d_vol_portos[link["@lporto"]] = [[0,0,0,0,0,0],[link["@c1"],link["@c2"],link["@c3"],link["@c4"],link["@c5"],link["@c6"]]]

        cnt=0
        with open(arqsai, 'w') as txt:
            txt.write("Volumes nas Ferrovias\nFerrovia"+csv_sep+"Volume_GSA"+csv_sep+"Volume_GSM"+csv_sep+"Volume_OGSM"+csv_sep+"Volume_GL"+csv_sep+"Volume_CGC"+csv_sep+"Volume_CGNC"+csv_sep+"Volume*km_GSA"+csv_sep+"Volume*km_GSM"+csv_sep+"Volume*km_OGSM"+csv_sep+"Volume*km_GL"+csv_sep+"Volume*km_CGC"+csv_sep+"Volume*km_CGNC\n")
            for ferro in d_ferrovias:
                txt.write(str(ferro)+csv_sep+str(d_ferrovias[ferro][0][0])+csv_sep+str(d_ferrovias[ferro][0][1])+csv_sep+str(d_ferrovias[ferro][0][2])+csv_sep+str(d_ferrovias[ferro][0][3])+csv_sep+str(d_ferrovias[ferro][0][4])+csv_sep+str(d_ferrovias[ferro][0][5])+csv_sep+str(d_ferrovias[ferro][1][0])+csv_sep+str(d_ferrovias[ferro][1][1])+csv_sep+str(d_ferrovias[ferro][1][2])+csv_sep+str(d_ferrovias[ferro][1][3])+csv_sep+str(d_ferrovias[ferro][1][4])+csv_sep+str(d_ferrovias[ferro][1][5])+"\n")
            txt.write("Volumes nos Portos\nPorto"+csv_sep+"Volume_ex_GSA"+csv_sep+"Volume_ex_GSM"+csv_sep+"Volume_ex_OGSM"+csv_sep+"Volume_ex_GL"+csv_sep+"Volume_ex_CGC"+csv_sep+"Volume_ex_CGNC"+csv_sep+"Volume_in_GSA"+csv_sep+"Volume_in_GSM"+csv_sep+"Volume_in_OGSM"+csv_sep+"Volume_in_GL"+csv_sep+"Volume_in_CGC"+csv_sep+"Volume_in_CGNC\n")
            for porto in d_vol_portos:
                #txt.write(str(porto)+csv_sep+str(d_vol_portos[porto][0])+csv_sep+str(d_vol_portos[porto][1])+"\n")
                txt.write(str(porto)+csv_sep+str(d_vol_portos[porto][0][0])+csv_sep+str(d_vol_portos[porto][0][1])+csv_sep+str(d_vol_portos[porto][0][2])+csv_sep+str(d_vol_portos[porto][0][3])+csv_sep+str(d_vol_portos[porto][0][4])+csv_sep+str(d_vol_portos[porto][0][5])+csv_sep+str(d_vol_portos[porto][1][0])+csv_sep+str(d_vol_portos[porto][1][1])+csv_sep+str(d_vol_portos[porto][1][2])+csv_sep+str(d_vol_portos[porto][1][3])+csv_sep+str(d_vol_portos[porto][1][4])+csv_sep+str(d_vol_portos[porto][1][5])+"\n")
