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
        # formato: matrizes=[Ordem, Origem Fratar,Destino Fratar,mf base,2019,2020,2021,2022,2023,2024,2025,2026,2027,2028,2029,2030,2031,2032,2033,2034,2035,2036,2037,2038,2039,2040]
        dados_pesq = genfromtxt(arqent, dtype=[('Ordem',int),('Origem_Fratar',int),('Destino_Fratar',int),('mfbase',int),('2019',int),('2020',int),('2021',int),('2022',int),('2023',int),('2024',int),('2025',int),('2026',int),('2027',int),('2028',int),('2029',int),('2030',int),('2031',int),('2032',int),('2033',int),('2034',int),('2035',int),('2036',int),('2037',int),('2038',int),('2039',int),('2040',int)], delimiter=';')
        registros = len(dados_pesq)
        #FALTA COLOCAR COLUNA DE NUMERO DE ORDEM
        dp=sort(dados_pesq, order='mfbase')
        # INICIO
        cnt=1

        matsemme=[]
        matsemme_dados=[]

        dp_iter = inter(dp)
        next(dp_iter)
        while dp_iter.__length_hint__() > 0:
            mmatbase=db_iter[2]
            #abre as matrizes
            for jj in range(22):
                matsemme.append(emmebank.matrix("mf"+str(int(dp_iter[jj+3])))
                matsemme_dados.append(matsemme[jj].get_data(scenarioatu))
            #faz contas para os pares OD dessas matrizes
            while db_iter[2]==mmatbase and dp_iter.__length_hint__() > 0:
                for anos in range(1,22):
                    if matsemme_dados[0].get(db_iter[0],db_iter[1])>0:
                        resul=matsemme_dados[anos].get(db_iter[0],db_iter[1])/matbase_dados[0].get(db_iter[0],db_iter[1])
                        vresul.append(resul)
                    else:
                        vresul.append(0)
                cnt+=1
                mresul.append(vresul)
                next(dp_iter)

        '''
        for linha in dp:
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
            mresul.append(vresul)'''

        #escreve no arquivo
        resul = asarray(mresul)
        savetxt(arqsai, resul, fmt="%s", delimiter=";")

        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
