#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
'''Script para executar as etapas - Geração de viagens, Distribuicao, divisao modal e Alocacao.
TTC Engenharia de tráfego e de transportes
Eduardo Germani'''

import inro.modeller as _m
import inro.emme.desktop.app as _app
import time
import sys

class AlocaEmLote(_m.Tool()):
    seq_param = _m.Attribute(str)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Executa em lote o modelo quatro etapas",
                     description="Roda modelo completo de viagens",
                     branding_text="METRO-SP")

        pb.add_html('''
<p style="padding-left: 30px;">Entre com uma ou mais linhas de par&acirc;metros, conforme descrito a seguir:</p>
<table align="center" border="1" cellpadding="1" cellspacing="1" style="height:300px; width:610px">
<thead>
<tr>
<th scope="col" align="center">Par&acirc;metro</th>
<th scope="col" align="center">Tipo</th>
<th scope="col" align="center">Exemplo</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>N&uacute;mero do cen&aacute;rio existente*</strong></td>
<td>N&uacute;mero</td>
<td>2040</td>
</tr>
<tr>
<td><strong>Aloca TI?*</strong></td>
<td>0-nao 1-sim</td>
<td>1</td>
</tr>
<tr>
<td><strong>Aloca TC?*</strong></td>
<td>0-nao 1-sim</td>
<td>1</td>
</tr>
<tr>
<td><strong>Ano da proje&ccedil;&atilde;o de crescimento*</strong></td>
<td>2017, 2020, 2025, 2030, 2035 ou 2040</td>
<td>2030</td>
</tr>
<tr>
<td><strong>Cen&aacute;rio de proje&ccedil;&atilde;o*</strong></td>
<td>Pessimista, Pessimista2, Neutro ou Otimista</td>
<td>Pessimista</td>
</tr>
<tr>
<td>Matriz de Custo Generalizado de TI a ser utilizada</td>
<td>N&uacute;mero de matriz existente</td>
<td>132</td>
</tr>
<tr>
<td>Matriz de Custo Generalizado de TC a ser utilizada</td>
<td>N&uacute;mero de matriz existente</td>
<td>133</td>
</tr>
<tr>
<td>Ano da proje&ccedil;&atilde;o de crescimento para a Divis&atilde;o Modal</td>
<td>2017, 2020, 2025, 2030, 2035 ou 2040</td>
<td>2030</td>
</tr>
<tr>
<td>Matriz resultante de demanda de TI a ser salva</td>
<td>N&uacute;mero entre 150 e 999</td>
<td>151</td>
</tr>
<tr>
<td>Matriz resultante de demanda de TC a ser salva</td>
<td>N&uacute;mero entre 150 e 999</td>
<td>152</td>
</tr>
</tbody>
</table>
<p style="padding-left: 30px;">*Campos obrigat&oacute;rios</p>
<p>&nbsp;</p>
<p style="padding-left: 30px;">Exemplos:</p>
<p style="padding-left: 50px;">(2240, 1, 0, 2040, Pessimista, , , , ,)</p>
<p style="padding-left: 50px;">(30225, 1, 1, 2025, Neutro, 132, 133, 2017, 151, 152)</p>
<p>&nbsp;</p>
''')

        pb.add_text_box(tool_attribute_name="seq_param", 
            size=999999, title='Entre com a sequencia de parametros para alocacoes em lote', note='Cada linha sera uma rodada 4 etapas', multi_line=True)

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.seq_param)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Modelo executado com sucesso.")

    def __call__(self, seq_param):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioATU = modeller.scenario

        #--- Painel de Controle ---
        # ferramenta do modeller de alocação 4 etapas:
        str_4etapas = "TTC.QuatroEtapas"


        # Checa parametros
        if not seq_param:
            print( "Erro! sequencia de parametros nao pode estar vazia.")
            sys.exit()
           
        # -----------------
        tempo = time.time()
        # ==================
        print "início da execução: ", time.ctime()
        # ------------------
        tempotarefa = time.time()
        cnt=1
        linhas = seq_param.split("\n")
        for linha in linhas:
            if linha:
                print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
                # ------------------
                print "Sequencia {}: Parametros: {}".format(cnt,linha)
                # ------------------
                linha = linha.replace(" ","")
                if linha.startswith("("):
                    linha = linha[1:]
                if linha.endswith(")"):
                    linha = linha[:-1]
                vlinha = linha.split(",")
                #Transforma alguns argumentos de str para numero
                for parx in (1,2,3,7,8,9):
                    if vlinha[parx]:
                        vlinha[parx] = int(vlinha[parx])

                print(vlinha)
                quatro_etapas = _m.Modeller().tool(str_4etapas)
                print (vlinha[0],vlinha[1],vlinha[2],vlinha[3],vlinha[4],vlinha[5],vlinha[6],vlinha[7],vlinha[8],vlinha[9])
                quatro_etapas(vlinha[0],vlinha[1],vlinha[2],vlinha[3],vlinha[4],vlinha[5],vlinha[6],vlinha[7],vlinha[8],vlinha[9])
                cnt+=1
            tempotarefa = time.time()

        print "Fim da execucao. Tempo total decorrido: ", "%0.2f" % ((time.time()-tempo)/60), "min"
        # ------------------
