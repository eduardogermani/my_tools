#!/usr/bin/python2.5

import inro.modeller as _m
import traceback as _traceback

class IdentificaAreasDasLinhas(_m.Tool()):
    arqresult = _m.Attribute(unicode)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="SETP_25 - Identifica Areas das Linhas de Onibus",
                     description="Para cada linha de onibus, mostra as areas que seu itinerario atravessou",
                     branding_text="Rede do Estado de Sao Paulo")
        pb.add_select_file(
            tool_attribute_name="arqresult",
            window_type="save_file",
            file_filter="*",
            note="Nome do arquivo de saida com os resultados")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        try:
            self(self.arqresult)
            self.tool_run_msg = _m.PageBuilder.format_info(
            "Programa executado com sucesso!")
        except Exception, e:
            self.tool_run_msg += _m.PageBuilder.format_exception(
                e, _traceback.format_exc(e))
            raise

    @_m.logbook_trace(name="Identifica Areas das Linhas de Onibus", save_arguments=True)

    def __call__(self, arqresult):
        modeller = _m.Modeller()
        data_explorer = modeller.desktop.data_explorer()

        scenarioACT = modeller.scenario

        # Carrega a rede na memoria
        network = scenarioACT.get_network()

        txtout = open(arqresult,'w')
        # abre arquivo com correspondencias linhas+paradas
        for m_line in network.transit_lines():
            #if m_line.mode.id in ['r','l','t']:
                primeira=True
                txtsai=""
                areaant=""
                for seg in m_line.segments(include_hidden=True):
                    if seg["allow_alightings"]==True:
                        areaatu = str(int(seg.i_node["data3"]))
                        if areaatu <> areaant:
                            txtsai+=areaatu
                            areaant=areaatu
                #print txtsai
                txtout.write(m_line.id+" "+txtsai+'\n')
        txtout.close()
        #scenarioACT.publish_network(network)
