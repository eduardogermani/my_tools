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
            note="Coluna 1: linha; demais colunas: paradas")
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

        arqresult1 = open(arqresult, "w")
        # abre arquivo com secoes: linha;cidade1;cidade2
        for lines in network.transit_lines():
            primno=0
            for seg in lines.segments(include_hidden=False):
                if primno==0:
                    primno = seg.i_node.number
            arqresult1.write(lines.id+";"+str(primno)+"\n")
            
        arqresult1.close()
        scenarioACT.publish_network(network)
