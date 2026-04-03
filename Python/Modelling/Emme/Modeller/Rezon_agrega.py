#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
#
# Script para rezonear matriz do banco do Emme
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

class Rezon_agrega(_m.Tool()):
    mat_in = _m.Attribute(str)
    mat_out = _m.Attribute(int)
    partition = _m.Attribute(str)
    def page(self):
        pb = _m.ToolPageBuilder(self, title="Rezone uma matriz do banco do Emme",
                     description="Este script gera uma matriz agregada dentro do banco do Emme. Aperte Ctrl+k para ver progrersso",
                     branding_text="TTC")

        pb.add_select_matrix(tool_attribute_name="mat_in", filter=["FULL"], allow_none=True, id=True,
            title='Matriz original a ser rezoneada', note='escolha uma matriz existente')

        pb.add_select_partition(tool_attribute_name='partition', title='Entre com a particao a ser utilizada', note='', allow_none=False, multiple=False)

        pb.add_text_box(tool_attribute_name="mat_out", 
            size=4, title='Matriz resultante', note='Numero entre 1 e 999 - essa matriz sobrescrevera eventual matriz existente no banco', multi_line=False)

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.mat_in, self.mat_out, self.partition)
        self.tool_run_msg = _m.PageBuilder.format_info(
            "Rezoneamento criado com sucesso.")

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


    @_m.logbook_trace(name="Rezon_agrega", save_arguments=True)


    def __call__(self,mat_in, mat_out, partition):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioatu = _m.Modeller().scenario
        
        # ------------------
        print("inicio da execucao: ", time.ctime())
        # ------------------
        tempotarefa = time.time()
        #print("partition: ",partition.name)
        zones = scenarioatu.zone_numbers

        matin = emmebank.matrix(mat_in)
        if matin is None:
            return
        matin_data = matin.get_data()

        mfmatout = "mf"+str(mat_out)
        matout = emmebank.matrix(mfmatout)
        if matout is None:
            matout=emmebank.create_matrix(mfmatout)
        matout.description = matin.description+" - CL1000"
        matout_data = matout.get_data()
        #zera matout
        for p in zones:
            for q in zones:
                value = matout_data.set(p,q,0)

        #Rezoneia
        #partition_data = emmebank.partition(partition).get_data()
        partition_data = emmebank.partition('ga').get_data()
        for p in zones:
            for q in zones:
                value_in = matin_data.get(p,q)
                novo_p = partition_data.get(p)
                novo_q = partition_data.get(q)
                value = matout_data.get(novo_p,novo_q) + value_in
                matout_data.set(novo_p,novo_q,value)

        matout.set_data(matout_data)
        # ------------------
        print("fim da execucao: ", time.ctime())
        # ------------------
        