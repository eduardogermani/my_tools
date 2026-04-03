#!/usr/bin/python2.5
'''script para tentar ajustar um itinerario de linha que passa por uma serie de municipios (nos) sem ordem espacial.
Ele tenta por forca bruta encontrar a sequencia de nos intermediarios (t1 e t2 e dado como corretos) que minimiza o tamanho da linha.
recebe um arquivo texto com o seguinte formato:

a 'S2-04i' m 4 30 25 'PIRASSUNUNGA-AGUAS DA PRATA' 0 0 0 @ path=yes 8751 8490 
a 'S2-03i' m 4 30 25 'RIBEIRAO PRETO-CATANDUVA' 0 0 0 @ path=yes 19021 11235 18114 
a 'S2-01i' m 4 30 25 'PIRACICABA-APARECIDA' 0 0 0 @ path=yes 19024 23157 19027 9303 
a 'S2-08i' m 4 30 25 'ITAPUI-BAURU' 0 0 0 @ path=yes 23073 10335 10041 10230 10620 

e gera arquivo de saida reescrevendo o itinerario de menor distancia.
'''

import inro.modeller as _m
import traceback as _traceback
from itertools import permutations
import shlex

class AcertaItin(_m.Tool()):
    arqent = _m.Attribute(unicode)
    arqsai = _m.Attribute(unicode)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Camadas RMSP Base",
                     description="Cria camadas na rede da Regiao Metropolitana de Sao Paulo ",
                     branding_text="Rede da RMSP")
        pb.add_select_file(
            tool_attribute_name="arqent",
            window_type="file",
            file_filter="*",
            note="Arquivo .in com as linhas a serem acertadas")
        pb.add_select_file(
            tool_attribute_name="arqsai",
            window_type="save_file",
            file_filter="*",
            note="Nome do arquivo de saida com os resultados")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        try:
            self(self.arqent, self.arqsai)
            self.tool_run_msg = _m.PageBuilder.format_info(
            "Linhas acertadas com sucesso.")
        except Exception, e:
            self.tool_run_msg += _m.PageBuilder.format_exception(
                e, _traceback.format_exc(e))
            raise

    @_m.logbook_trace(name="CamadaRMSP.", save_arguments=True)


    def __call__(self, arqent, arqsai):
        modeller = _m.Modeller()
        data_explorer = modeller.desktop.data_explorer()
        emmebank = modeller.emmebank
        scenarioACT = modeller.scenario

        # Carrega a rede na memoria
        network = scenarioACT.get_network()

        arqsai1 = open(arqsai, "w")
        with open(arqent) as f:
            for line in f:
                #print line
                line = line.rstrip("\n")
                line_cab =  line[:line.find("path=yes")+9]
                line_itin = line[line.find("path=yes")+9:]
                line_itin_splt = line_itin.split()
                len_itin = len(line_itin_splt)
                print line_cab,len_itin
                #line_splt = shlex.split(line)
                #print line_splt
                #primeira=True
                if len_itin>3:
                    #constroi matriz de distancias
                    mat_dist = [[0 for x in range(len_itin)] for y in range(len_itin)]
                    line_remain = line_itin_splt[:]  #clona a lista (b=a[:] e diferente de b=a este so cria um pointer novo)
                    for noitin in line_itin_splt:
                        spt = network.shortest_path_tree(noitin,"length")
                        line_remain.remove(noitin)
                        #print line_itin_splt, noitin, line_remain
                        for noremain in line_remain:
                            custoatu = spt.cost_to_node(noremain)
                            mat_dist[line_itin_splt.index(noitin)][line_itin_splt.index(noremain)]=custoatu
                            mat_dist[line_itin_splt.index(noremain)][line_itin_splt.index(noitin)]=custoatu
                    #print mat_dist    
                    #compara comprimento de todos os itinerarios possiveis
                    t1 = line_itin_splt[0]
                    t2 = line_itin_splt[-1]
                    possible_itins=list(permutations(line_itin_splt[1:-1],len(line_itin_splt)-2))
                    minlen = 999999.9
                    itin_otimo = ""
                    for itinatu in possible_itins:
                        itinatutot = [t1]+list(itinatu)+[t2]
                        somaitin=0
                        for j in range(len(itinatutot)-1):
                            somaitin += mat_dist[line_itin_splt.index(itinatutot[j])][line_itin_splt.index(itinatutot[j+1])]

                        print " ".join(itinatu), " - ", somaitin
                        if somaitin<minlen:
                            minlen = somaitin
                            itin_otimo = " ".join(itinatutot)
                    arqsai1.write(line_cab+" "+itin_otimo+"\n")
                else:
                    arqsai1.write(line+"\n")
    
        arqsai1.close()
