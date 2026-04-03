import os
from inro.emme.desktop import *
import inro.modeller as _modeller
from math import sqrt

class impWork(_modeller.Tool()):
    scenarios = _modeller.Attribute(list)
    my_text_att = _modeller.Attribute(str)
    modos=_modeller.Attribute(list)
    scenarioORG = _modeller.Attribute(_modeller.InstanceType)
    scenarioTGT = _modeller.Attribute(int)	
    def page(self):
        pb = _modeller.ToolPageBuilder(self, title="Cria Conectores",
            description="Cria conexao dos centroides com no mais proximo",
            branding_text="Cria Conectores")
		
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
		modeller = _modeller.Modeller()
		my_data_explorer = modeller.desktop.data_explorer()
		my_database = my_data_explorer.active_database()
		my_app = app.connect()
		copy_scen = modeller.tool("inro.emme.standard.data.scenario.copy_scenario")
		scenarioACT = copy_scen(from_scenario=self.scenarioORG,
                      scenario_id=self.scenarioTGT,
                      scenario_title="Copia com conectores do cenario "+self.scenarioORG.id,
                      overwrite_flag=True)
		network = scenarioACT.get_network()
		for nodei in network.nodes():
			if nodei.is_centroid and nodei.number!=400000:
				menordist=999999999.9
				menorno=''
				for nodej in network.regular_nodes():
					if nodej["data1"]>0:
						dist = sqrt(((float(nodei["x"])-float(nodej["x"]))**2)+((float(nodei["y"])-float(nodej["y"]))**2))*0.001
						if dist < menordist:
							menordist=dist
							menorno = nodej.id
				network.create_link(nodei.id, menorno, "c".split())
				network.create_link(menorno, nodei.id, "c".split())
				
		scenarioACT.publish_network(network)