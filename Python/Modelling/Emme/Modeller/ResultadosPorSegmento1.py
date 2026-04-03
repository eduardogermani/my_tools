#!/usr/bin/python2.5

import inro.modeller as _m
import traceback as _traceback

class ResultadosPorSegmento(_m.Tool()):
    linhasComParadas = _m.Attribute(unicode)
    arqresult = _m.Attribute(unicode)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="SETPESP",
                     description="Tira resultados das linhas por secoes",
                     branding_text="Rede do ESP")
        pb.add_select_file(
            tool_attribute_name="linhasComParadas",
            window_type="file",
            file_filter="*",
            note="linha no_inicio_secao no_fim_scao")
        pb.add_select_file(
            tool_attribute_name="arqresult",
            window_type="save_file",
            file_filter="*",
            note="Nome do arquivo de saida com os resultados")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        try:
            self(self.linhasComParadas, self.arqresult)
            self.tool_run_msg = _m.PageBuilder.format_info(
            "Paradas ajustadas com sucesso!")
        except Exception, e:
            self.tool_run_msg += _m.PageBuilder.format_exception(
                e, _traceback.format_exc(e))
            raise

    @_m.logbook_trace(name="Ajusta Paradas", save_arguments=True)

    def __call__(self, linhasComParadas, arqresult):
        modeller = _m.Modeller()
        data_explorer = modeller.desktop.data_explorer()
        emmebank = modeller.emmebank
        scenarioACT = modeller.scenario

        # Carrega a rede na memoria
        network = scenarioACT.get_network()

        # abre arquivo com secoes: linha;cidade1;cidade2
        arqresult1 = open(arqresult, "w")
        with open(linhasComParadas) as f:
            for line in f:
                #print line
                line = line.rstrip("\n")
                line_splt = line.split()
                #print line_splt
                primeira=True
                linha=line_splt[0]
                noa=line_splt[1]
                nob=line_splt[2]
                mlineatu = network.transit_line(linha)
                valpedag=0.0
                erro=""
                nasecao=False
                #print mlineatu.id
                for seg in mlineatu.segments(include_hidden=True):
                    if seg.i_node.number == int(noa):
                        nasecao=True
                    if seg.i_node.number == int(nob):
                        nasecao=False
                    if nasecao:
                        valpedag+=seg["data1"]
                    #print seg.i_node.number,noa,nob,nasecao,seg["data1"],valpedag
                if nasecao:  #terminou abruptamente
                    #print "erro! - termino abrupto do caminho da linha ",linha
                    erro=";ERRO"
                arqresult1.write(linha+";"+noa+";"+nob+";"+str(round(valpedag,3))+erro+"\n")
        arqresult1.close()
        #scenarioACT.publish_network(network)
