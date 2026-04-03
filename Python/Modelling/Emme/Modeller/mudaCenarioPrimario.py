import inro.modeller as _m
import inro.emme.desktop.app as _app

my_app = _app.connect()
data_explorer = my_app.data_explorer()
modeller = _m.Modeller()
emmebank = modeller.emmebank

scen = emmebank.scenario(2021)
data_explorer.replace_primary_scenario(scen) 

