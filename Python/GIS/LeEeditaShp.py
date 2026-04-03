'''Script que abre e edita shape files.
   Elimina links cujso modos contém M,m,r,R,P, e elimina várias colunas'''

import pandas as pd
import geopandas as gpd

d_in = {"D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22023\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano0.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22025\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano1.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22026\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano2.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22027\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano3.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22028\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano4.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22029\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano5.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_22030\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano6.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_32031\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano7.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_32032\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano8.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_32033\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano9.shp",
        "D:\TTC\ProjetosAtivos\IFCO03\Tecnica\Refe_IFCO03-FINAL_L1e2\Rede_IFCO03\Media\Scenario_32034\emme_links.shp":"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Emme\Redes_em_Shp\Vias_ano10.shp"}


modos_a_apagar = ["m","M","r", "R", "P", "n"]

for filein in d_in:
    file_out_vias = d_in[filein]

    db_vias = gpd.read_file(filein)
    crs = db_vias.crs

    db_vias = db_vias.loc[~db_vias["MODES"].isin(modos_a_apagar)]

    db_vias = db_vias.drop(['ID', 'INODE', 'JNODE', 'LENGTH', 'TYPE', 'MODES', 'LANES', 'VDF',
              'DATA1', 'DATA2', 'DATA3', 'VOLAU', 'VOLAD', 'TIMAU', '@capac', '@csl1', '@csl10', '@csl2', '@csl3', '@csl4', '@csl5',
              '@csl6', '@csl7', '@csl8', '@csl9', '@ctg_auto', '@ctg_auto_',
              '@ctg_auto0', '@ctg_cam', '@ctg_lote1', '@ctg_lote2', '@custc',
              '@custk', '@custo', '@l_rt_gate', '@l_rt_seca', '@lbus', '@lod',
              '@lportico', '@lportico_', '@lsel', '@lsel1', '@lsellk', '@lsellk1',
              '@pedag', '@pzmrc', '@sp312', '@sp312o', '#lpraca'], axis=1)

    #gdb_vias = gpd.GeoDataFrame(db_vias, crs=crs)
    db_vias.to_file(driver='ESRI Shapefile', filename=file_out_vias)