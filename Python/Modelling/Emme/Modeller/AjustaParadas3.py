#!/usr/bin/python2.5

import inro.modeller as _m
import traceback as _traceback

class AjustaParadas2(_m.Tool()):
    scenarioORG = _m.Attribute(_m.InstanceType)
    scenarioTGT = _m.Attribute(int)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Camadas RMSP Alt2",
                     description="Cria camadas na rede da Regiao Metropolitana de Sao Paulo - Alt1 ",
                     branding_text="Rede da RMSP")
        pb.add_select_scenario(
            tool_attribute_name="scenarioORG",
            title="Selecione o cenario de origem",
            note="Este cenario nao sera alterado")
        pb.add_text_box(
            tool_attribute_name="scenarioTGT",size=5,
            title="Defina o cenario de destino",
            note="Este cenario sera criado", multi_line=False)

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        try:
            self(self.scenarioORG, self.scenarioTGT)
            self.tool_run_msg = _m.PageBuilder.format_info(
            "Paradas ajustadas com sucesso!")
        except Exception, e:
            self.tool_run_msg += _m.PageBuilder.format_exception(
                e, _traceback.format_exc(e))
            raise

    @_m.logbook_trace(name="Ajusta Paradas", save_arguments=True)

    def __call__(self, scenarioORG, scenarioTGT):
        modeller = _m.Modeller()
        data_explorer = modeller.desktop.data_explorer()

        #Copia o cenario e o torna ativo
        '''copy_scen = modeller.tool("inro.emme.data.scenario.copy_scenario")
        scenarioACT = copy_scen(from_scenario=self.scenarioORG,
                      scenario_id=self.scenarioTGT,
                      scenario_title="Copia com paradas ajustadas do "+self.scenarioORG.id,
                      overwrite=True)

        modeller.desktop.refresh_data()
        desktop_scen = data_explorer.active_database().scenario_by_number(scenarioTGT)
        desktop_path = data_explorer.active_database().core_emmebank.path
        data_explorer.replace_primary_scenario(desktop_scen)'''
        scenarioACT = modeller.scenario

        #setar o numero de digitos dos nos para 6
        change_database_props = modeller.tool("inro.emme.data.database.change_database_properties")
        change_database_props(emmebank_node_number_digits=6)

        # Carrega a rede na memoria
        network = scenarioACT.get_network()

        txtout = open('P:/SETP_25-Onibus_Rod_SP/TECNICA/Emme/Scripts/linhasareas.txt','w')
        # abre arquivo com correspondencias linhas+paradas
        for m_line in network.transit_lines():
            if m_line.mode.id in ['r','l','t']:
                primeira=True
                txtsai=""
                areaant=""
                for seg in m_line.segments(include_hidden=True):
                    if seg["allow_alightings"]==True:
                        areaatu = str(int(seg.i_node["data2"]))
                        if areaatu <> areaant:
                            txtsai+=areaatu
                            areaant=areaatu
                #print txtsai
                txtout.write(m_line.id+" "+txtsai+'\n')
        txtout.close()
        #scenarioACT.publish_network(network)
