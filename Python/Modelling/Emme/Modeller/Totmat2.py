#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
#
# Script para gerar arquivo CSV com totais de todas as matrizes mf do banco
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#

import inro.modeller as _m
import inro.emme.desktop.app as _app
import time
import os
import tempfile
import numpy as np
import json as _json
#from numpy import genfromtxt, asarray, savetxt

class Totmat(_m.Tool()):

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Gera arquivo com totais das matrizes mf",
                     description="Este script gera arquivo totmat.csv com totais das matrizes mf do banco. Aperte Ctrl+k para ver progrersso",
                     branding_text="TTC")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self()
        self.tool_run_msg = _m.PageBuilder.format_info(
            "Totais Criados com sucesso.")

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


    @_m.logbook_trace(name="ScriptTotMat.", save_arguments=True)


    def __call__(self):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioatu = _m.Modeller().scenario
        
        # ------------------
        print("inicio da execucao: ", time.ctime())
        # ------------------
        tempotarefa = time.time()

        # ------------------
        # Painel de controle
        # ------------------

        # Arquivos externos:
        pasta_atual=os.getcwd()  #a pasta scripts do banco atual
        database_atual=emmebank.path
        path_database_atual = "\\".join(database_atual.split('\\')[:-1])
        arqsai= path_database_atual+"\\MatTot.csv"
        # matrizes

        # INICIO
        cnt=0
        txt=open(arqsai, 'w')
        for mat in emmebank.matrices():
            mattot=0
            matbase = emmebank.matrix(mat)
            np_matbase_dados = matbase.get_numpy_data(scenarioatu)
            print(mat.id)
            txt.write(matbase.id+","+matbase.name+","+matbase.description+","+str(np.sum(np_matbase_dados))+"\n")
        txt.close()
        print("%0.2f" % ((time.time()-tempotarefa)/60), "min")
        # ------------------
