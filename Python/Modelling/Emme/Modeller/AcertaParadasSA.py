#!/usr/bin/python2.5
'''script para acertar as paradas ao longo do itinerario da linha. Ele proibe o emb/des de todos os pontos e depois consulta o arquivo de entrada e permite nos nos de parada.
Le um arquivo no formato de entrada de linha.
'''

import inro.modeller as _m
import traceback as _traceback
import shlex

class AcertaParadasSA(_m.Tool()):
    scenarioORG = _m.Attribute(_m.InstanceType)
    scenarioTGT = _m.Attribute(int)
    arqent = _m.Attribute(unicode)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Acerta paradas situacao atual",
                     description="Acerta permissoes de paradas e proibe emb/des fora delas",
                     branding_text="Rede do ESP")
        pb.add_select_scenario(
            tool_attribute_name="scenarioORG",
            title="Selecione o cenario de origem",
            note="Este cenario nao sera alterado")
        pb.add_text_box(
            tool_attribute_name="scenarioTGT",size=5,
            title="Defina o cenario de destino",
            note="Este cenario sera criado", multi_line=False)
        pb.add_select_file(
            tool_attribute_name="arqent",
            window_type="file",
            file_filter="*",
            note="Arquivo .in com as as paradas das linhas (formato emme)")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        try:
            self(self.scenarioTGT,self.scenarioORG, self.arqent)
            self.tool_run_msg = _m.PageBuilder.format_info(
            "Linhas acertadas com sucesso.")
        except Exception, e:
            self.tool_run_msg += _m.PageBuilder.format_exception(
                e, _traceback.format_exc(e))
            raise

    @_m.logbook_trace(name="CamadaRMSP.", save_arguments=True)


    def __call__(self, scenarioTGT, scenarioORG, arqent):
        modeller = _m.Modeller()
        data_explorer = modeller.desktop.data_explorer()
        emmebank = modeller.emmebank
        scenarioACT = modeller.scenario

        #Copia o cenario e o torna ativo
        copy_scen = modeller.tool("inro.emme.data.scenario.copy_scenario")
        scenarioACT = copy_scen(from_scenario=self.scenarioORG,
                      scenario_id=self.scenarioTGT,
                      scenario_title="Copia com paradas ajustadas do "+self.scenarioORG.id,
                      overwrite=True)

        modeller.desktop.refresh_data()
        desktop_scen = data_explorer.active_database().scenario_by_number(scenarioTGT)
        desktop_path = data_explorer.active_database().core_emmebank.path
        data_explorer.replace_primary_scenario(desktop_scen)

        #setar o numero de digitos dos nos para 6
        change_database_props = modeller.tool("inro.emme.data.database.change_database_properties")
        change_database_props(emmebank_node_number_digits=6)

        # Carrega a rede na memoria
        network = scenarioACT.get_network()

        lin_rodo = False
        # Le arquivo de entrada
        with open(arqent) as f:
            for line in f:
                #print line
                line = line.rstrip("\n")
                line_splt = shlex.split(line)
                print line_splt
                if line[:1]=="a":
                    line_emme_atu = network.transit_line(line_splt[1])
                    print line_splt[1]
                    if line_emme_atu.mode.id in ['r','l','t']:
                        lin_rodo = True
                        print "linha rodoviaria"
                        for segmento in line_emme_atu.segments(include_hidden=True):
                            segmento["allow_boardings"]=False
                            segmento["allow_alightings"]=False
                    else:
                        lin_rodo = False
                elif line[:1]==" " and lin_rodo:
                    for parada in line_splt:
                        if parada.isdigit():
                            for segmento in line_emme_atu.segments(include_hidden=True):
                                if segmento.i_node.number == int(parada):
                                    segmento["allow_boardings"]=True
                                    segmento["allow_alightings"]=True
                                    print "permitiu no ",segmento.i_node.number
                                    
        scenarioACT.publish_network(network)
