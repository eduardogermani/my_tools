#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
#
# Script para extrair a descricao de uma matriz, para ser usado no Flow
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#

import inro.modeller as _m
import inro.emme.desktop.app as _app
import json as _json

class Desc_mat(_m.Tool()):
    matin = _m.Attribute(str)
    mat_descr = _m.Attribute(str)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Extrai descricao de uma matriz",
                     description="Este script extrai e retorna a descricao de uma matriz fornecida",
                     branding_text="TTC")
        pb.add_text_box(tool_attribute_name="matin",size=8,
            title="Nome da matriz",
            note="exemplo: mf84", multi_line=False)
        pb.add_text_box(tool_attribute_name="mat_descr",size=50,
            title="Descricao da matriz",
            note="exemplo: matriz de zeros", multi_line=False)

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.matin, self.mat_descr)
        self.tool_run_msg = _m.PageBuilder.format_info(
            "Script rodado com sucesso.")

    def to_snapshot(self):
        # the list of Attributes as a Python dictionary
        
        snapshot = {"matin": self.matin,
                            "mat_descr": self.mat_descr}
        '''    "string_input": self.string_input,
            "int_input": self.int_input,
            # serialize the scenario as the scenario ID (a string)
            "scenario_input": self.scenario_input.id
        }'''
        # Return a JSON string version of the dictionary
        return _json.dumps(snapshot)

    def from_snapshot(self, snapshot):
        # Convert the JSON string back to a Python dictionary
        snapshot = _json.loads(snapshot)
        #self.string_input = snapshot["string_input"]
        #self.int_input = snapshot["int_input"]
        self.matin = snapshot["matin"]
        
        # De-serialize the stored scenario ID
        # that is, lookup the scenario from the emmebank using
        # the stored scenario ID
        emmebank = _m.Modeller().emmebank
        self.mat_descr = emmebank.matrix(snapshot["matin"]).description

    @_m.logbook_trace(name="ScriptTotMat.", save_arguments=True)

    def __call__(self, matin, mat_descr):
        emmebank = _m.Modeller().emmebank
        #print(emmebank.matrix(matin).description)
        self.mat_descr = emmebank.matrix(matin).description
