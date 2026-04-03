#!/usr/bin/python2.7
# -*- coding: cp1252 -*-

# Script para rodar Fratar no projeto do TIC - Trem Intercidades
#
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#

import inro.modeller as _m
import inro.emme.desktop.app as _app
import time
import os
import tempfile
from numpy import float32

class AlocaTIC(_m.Tool()):
    scenarioORG = _m.Attribute(_m.InstanceType)
    matentfratar = _m.Attribute(str)
    matsaifratar = _m.Attribute(str)
    #scenarioCAM = _m.Attribute(int)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Roda Modelo do TIC e Fratar",
                     description="Este script roda os modelos do TIC",
                     branding_text="Rede da Macrometropole de Sao Paulo")

        pb.add_select_scenario(
            tool_attribute_name="scenarioORG",
            title="Selecione o cenario de origem",
            note="Este cenario sera alocado mas nao tera a rede alterada")

        pb.add_select_matrix(tool_attribute_name="matentfratar", 
            title='Matriz a ser fratarizada', 
            note='Essa matriz nao sera alterada', filter=['FULL'],
            allow_none=False, id=True, multiple=False)

        pb.add_select_matrix(tool_attribute_name="matsaifratar", 
            title='Matriz a ser salva',
            note='Essa matriz sera alterada', filter=['FULL'],
            allow_none=False, id=True, multiple=False)

        #pb.add_text_box(tool_attribute_name="scenarioCAM",size=5,
        #    title="Defina o cenario de destino",
        #    note="Este cenario sera a copia com camadas do cenario de origem", multi_line=False)

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.scenarioORG, self.matentfratar, self.matsaifratar)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Fratar e alocacao realizadas com sucesso.")

    @_m.logbook_trace(name="ScriptDeAlocacao.", save_arguments=True)


    def __call__(self, scenarioORG, matentfratar, matsaifratar):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank

        tempo = time.time()
        # ------------------
        print "início da execução: ", time.ctime()
        # ------------------

        # ------------------
        print "Parte 1: Fratar",
        # ------------------
        tempotarefa = time.time()
        
        matentfratarmo = "mo"+matentfratar[2:]
        matentfratarmd = "md"+matentfratar[2:]
        #objmatsaifratar = emmebank.matrix(matsaifratar)

        balance_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_balancing")
        balance_matrix_spec = {
                "type": "MATRIX_BALANCING",
                "od_values_to_balance": "mf1",
                "origin_totals": "mo1",
                "destination_totals": "md1",
                "third_dimension": None,
                "constraint": {
                    "by_zone": None,
                    "by_value": None
                },
                "results": {
                    "od_balanced_values": "mf21",
                    "origin_coefficients": None,
                    "destination_coefficients": None
                },
                "max_iterations": 200,
                "max_relative_error": 0.0001
            }

        #balance_matrix_spec["od_values_to_balance"] = matentfratar
        #balance_matrix_spec["origin_totals"] = matentfratarmo
        #balance_matrix_spec["destination_totals"] = matentfratarmd
        balance_matrix_spec["results"]["od_balanced_values"] = matsaifratar

        # Corrige totais que nao batem
        matmf1 = emmebank.matrix("mf1")
        matmo1 = emmebank.matrix("mo1")
        matmd1 = emmebank.matrix("md1")
        matfull= emmebank.matrix(matentfratar)
        matorg = emmebank.matrix(matentfratarmo)
        matdst = emmebank.matrix(matentfratarmd)
        matorg_dados = matorg.get_data(scenarioORG)
        matdst_dados = matdst.get_data(scenarioORG)
        matorgtot, matdsttot = 0,0
        for zonanum in matorg_dados.indices[0]:
            matorgtot += matorg_dados.get(zonanum)
        for zonanum in matdst_dados.indices[0]:
            matdsttot += matdst_dados.get(zonanum)
        if  abs((matorgtot/matdsttot)-1) > balance_matrix_spec["max_relative_error"]:
            matmedia=(matorgtot+matdsttot)/2
            for zonanum in matdst_dados.indices[0]:
                resul = matorg_dados.get(zonanum)*(matmedia/matorgtot)
                matorg_dados.set(zonanum, resul)
                resul = matdst_dados.get(zonanum)*(matmedia/matdsttot)
                matdst_dados.set(zonanum, resul)
        matmo1.set_data(matorg_dados,scenarioORG)
        matmd1.set_data(matdst_dados,scenarioORG)

        # Corrige zeros na matriz mf
        matfull_dados = matfull.get_data(scenarioORG)
        for zonaorg in matorg_dados.indices[0]:
            for zonadst in matdst_dados.indices[0]:
                resul = matfull_dados.get(zonaorg,zonadst)+0.0001
                matfull_dados.set(zonaorg,zonadst,resul)
        matmf1.set_data(matfull_dados,scenarioORG)

        #realiza balanceamento
        report = balance_matrix(specification=balance_matrix_spec, scenario=scenarioORG)


        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
        print "Fim da execucao. Tempo total decorrido: ", "%0.2f" % ((time.time()-tempo)/60), "min"
        # ------------------
        

