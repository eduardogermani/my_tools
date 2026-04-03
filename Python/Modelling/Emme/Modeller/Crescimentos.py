#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
#
# Script para gerar fatores de crescimento para aplicar aos fatores de expansao da pesquisa de caminhoes do PAM-TL
#
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
#

import inro.modeller as _m
import inro.emme.desktop.app as _app
import time
import os
import tempfile
from numpy import genfromtxt, asarray, savetxt

class Crescimentos(_m.Tool()):

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Gera fatores de crescimento para pesquisa de caminhoes da Macro Metropole Paulista",
                     description="Este script gera arquivo CSV com fatores de crescimento para os fat. expansao",
                     branding_text="Rede da Macro Metropole Paulista")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self()
        self.tool_run_msg = _m.PageBuilder.format_info(
            "Matrizes Criadas com sucesso.")

    @_m.logbook_trace(name="ScriptCrescimentos.", save_arguments=True)


    def __call__(self):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioatu = _m.Modeller().scenario
        
        # ------------------
        print "inicio da execucao: ", time.ctime()
        # ------------------

        # ------------------
        print "Parte 1: Roda Fratar: "
        # ------------------
        tempotarefa = time.time()

        # ------------------
        # Painel de controle
        # ------------------

        # Arquivos externos:
        pasta_atual=os.getcwd()  #a pasta scripts do banco atual
        database_atual=emmebank.path
        path_database_atual = "\\".join(database_atual.split('\\')[:-1])
        arqent= path_database_atual+"\\pasta1.csv"
        arqsai= path_database_atual+"\\pastaSai.csv"
        # matrizes
        # formato: matrizes=[Origem Fratar,Destino Fratar,mf base,2019,2020,2021,2022,2023,2024,2025,2026,2027,2028,2029,2030,2031,2032,2033,2034,2035,2036,2037,2038,2039,2040]
        dados_pesq = genfromtxt(arqent, delimiter=';')
        registros = len(dados_pesq)

        # INICIO
        cnt=1
        mresul=[]
        for linha in dados_pesq:
            print "Registro: "+str(cnt)+"/"+str(registros)
            #Vetor resultado
            vresul=[]
            #matriz ano base
            matbase = emmebank.matrix("mf"+str(int(linha[2])))
            matbase_dados = matbase.get_data(scenarioatu)
            for anos in range(3,25):
                if matbase_dados.get(linha[0],linha[1])>0:
                    matfut = emmebank.matrix("mf"+str(int(linha[anos])))
                    matfut_dados = matfut.get_data(scenarioatu)
                    resul=matfut_dados.get(linha[0],linha[1])/matbase_dados.get(linha[0],linha[1])
                    vresul.append(resul)
                else:
                    vresul.append(0)
            cnt+=1
            mresul.append(vresul)

        #escreve no arquivo
        resul = asarray(mresul)
        savetxt(arqsai, resul, fmt="%s", delimiter=";")

        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
