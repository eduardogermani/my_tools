#!/usr/bin/python2.5

import inro.modeller as _m
from inro.emme.desktop import *
import os

class MyBackground(model.Background):

    def on_initialize(self, event):
        # if you have any initialization
        #my_app = app.connect()
        """my_app = app.connect()
        my_root_ws_f = my_app.root_worksheet_folder()
        basenet_ws_i = my_root_ws_f.find_item(["Relatorio"])
        #try:
        basenet_ws = basenet_ws_i.open()
        #except:
        #    pass
        # Maximiza o Worksheet
        basenet_ws.maximize_window()
        # Abre uma view especifica
        my_root_view_f = my_app.root_view_folder()
        my_view_i = my_root_view_f.find_item(["Geral"])
        try:
            worksheet.set_worksheet_view(basenet_ws,my_view_i)
        except:
            pass"""
        # including sizer setup, do it here
        pass
    def on_btnImprime_mouseClick(self, event):
        # Abre um Worksheet especifico
        #my_app = inro.emme.desktop.app.connect()
        my_app = app.connect()
        my_root_ws_f = my_app.root_worksheet_folder()
        basenet_ws_i = my_root_ws_f.find_item(["Relatorio"])
        try:
            basenet_ws = basenet_ws_i.open()
        except:
            pass
        # Maximiza o Worksheet
        basenet_ws.maximize_window()
        # Abre uma view especifica
        my_root_view_f = my_app.root_view_folder()
        my_view_i = my_root_view_f.find_item(["Geral"])
        try:
            worksheet.set_worksheet_view(basenet_ws,my_view_i)
        except:
            pass
        if self.components.volumeDeAutos.IsChecked():
            # Turn on/off layer display
            basenet_ws.layer(layer_name="LegendaCam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="LegendaAutos").par("SFlag").set(True)
            basenet_ws.layer(layer_name="VolumesCam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="VolumesAutos").par("SFlag").set(True)
            # Set the margins and save the print view as an image
            m = types.Margins()
            m.left = 5.0
            m.top = 5.0
            m.right = 5.0
            m.bottom = 5.0
            image_filepath = os.path.join(os.getcwd(), "VolumeDeAutos.png")
            basenet_ws.export_print_view(image_filepath, 2, 100, m)
        if self.components.volumeDeCaminhes.IsChecked():
            # Turn on/off layer display
            basenet_ws.layer(layer_name="LegendaCam").par("SFlag").set(True)
            basenet_ws.layer(layer_name="LegendaAutos").par("SFlag").set(False)
            basenet_ws.layer(layer_name="VolumesCam").par("SFlag").set(True)
            basenet_ws.layer(layer_name="VolumesAutos").par("SFlag").set(False)
            # Set the margins and save the print view as an image
            m = types.Margins()
            m.left = 5.0
            m.top = 5.0
            m.right = 5.0
            m.bottom = 5.0
            image_filepath = os.path.join(os.getcwd(), "VolumeDeCaminhoes.png")
            basenet_ws.export_print_view(image_filepath, 2, 100, m)
        if self.components.comparaoDeAutos.IsChecked():
            # Turn on/off layer display
            basenet_ws.layer(layer_name="Legend Comp").par("SFlag").set(True)
            basenet_ws.layer(layer_name="Legend Auto").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Cam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Titulo Compara Cam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Titulo Compara Autos").par("SFlag").set(True)
            basenet_ws.layer(layer_name="Legend Titulo Autos").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Titulo Cam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Comp Cam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Comp Auto").par("SFlag").set(True)
            basenet_ws.layer(layer_name="Link value Autos").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Link value Cam").par("SFlag").set(False)
            # abre cenario 20
            my_data_explorer = my_app.data_explorer()
            my_database = my_data_explorer.active_database()
            try:
                scen20 = my_database.scenario_by_number(20)
            except:
                pass
            # Open scenario 20 
            my_data_explorer.open_scenario(scen20)
            # Set the margins and save the print view as an image
            m = types.Margins()
            m.left = 5.0
            m.top = 5.0
            m.right = 5.0
            m.bottom = 5.0
            image_filepath = os.path.join(os.getcwd(), "ComparacaoDeAutos.png")
            basenet_ws.export_print_view(image_filepath, 2, 100, m)
        if self.components.comparaoDeCaminhes.IsChecked():
            # Turn on/off layer display
            basenet_ws.layer(layer_name="Legend Comp").par("SFlag").set(True)
            basenet_ws.layer(layer_name="Legend Auto").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Cam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Titulo Compara Cam").par("SFlag").set(True)
            basenet_ws.layer(layer_name="Legend Titulo Compara Autos").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Titulo Autos").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Legend Titulo Cam").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Comp Cam").par("SFlag").set(True)
            basenet_ws.layer(layer_name="Comp Auto").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Link value Autos").par("SFlag").set(False)
            basenet_ws.layer(layer_name="Link value Cam").par("SFlag").set(False)
            # Set the margins and save the print view as an image
            m = types.Margins()
            m.left = 5.0
            m.top = 5.0
            m.right = 5.0
            m.bottom = 5.0
            image_filepath = os.path.join(os.getcwd(), "ComparacaoDeCaminhoes.png")
            basenet_ws.export_print_view(image_filepath, 2, 100, m)
if __name__ == '__main__':
    global basenet_ws
    appl = model.Application(MyBackground)
    appl.MainLoop()
