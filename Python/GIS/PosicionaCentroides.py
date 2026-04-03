'''Script para encontrar o melhor posicionamento dos centroides de cada município, considerando as manchas urbanas.
Par cada município, busca a maior mancha urbana. Caso não tenha manch urbana, localiza o centroide no baricentro do municipio.'''

import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
import warnings

warnings.filterwarnings("ignore")
def get_centroid_position(zone_geom, db_urban_areas):

    # Find urban areas that intersect with the zone
    intersecting_urban = db_urban_areas[db_urban_areas.intersects(zone_geom)]

    '''O problema com o codigo abaixo eh que se a area do municipio vizinho encostar na fronteira ele considera como se estivesse na zona.
    if not intersecting_urban.empty:
        # Calculate the area of each intersecting urban area
        intersecting_urban['calc_area'] = intersecting_urban.geometry.area
        
        # Find the urban area with the largest area
        largest_urban = intersecting_urban.loc[intersecting_urban['calc_area'].idxmax()]
        
        # Get the centroid of the largest urban area
        centroid = largest_urban.geometry.centroid
    else:
        # Get the centroid of the largest urban area
        centroid = zone_geom.centroid
    #print(centroid)
    return str(centroid.x)+" "+str(centroid.y)'''

    '''# Considera as manchas urbanas que estao pelo menos 50% dentro da zona
    if not intersecting_urban.empty:
        # Calculate the area of each intersecting urban area and the area within the zone
        intersecting_urban['total_area'] = intersecting_urban.geometry.area
        intersecting_urban['intersection_area'] = intersecting_urban.geometry.intersection(zone_geom).area
        intersecting_urban['percentage_within'] = (intersecting_urban['intersection_area'] / intersecting_urban['total_area']) * 100
        
        # Filter only urban areas with more than 50% within the zone
        valid_urban = intersecting_urban[intersecting_urban['percentage_within'] > 50]
        
        if not valid_urban.empty:
            # Find the urban area with the largest area among valid ones
            largest_urban = valid_urban.loc[valid_urban['total_area'].idxmax()]
            centroid = largest_urban.geometry.centroid
        else:
            # If no urban area has >50% within zone, use zone centroid
            centroid = zone_geom.centroid
    else:
        # If no intersecting urban areas, use zone centroid
        centroid = zone_geom.centroid
        
    return str(centroid.x) + " " + str(centroid.y)'''

    #esta versão considera apenas as porçoes das manchas urbanas que estao dentro da zona
    if not intersecting_urban.empty:
        # Calcula apenas a parte de cada área urbana que está dentro da zona
        intersecting_urban['clipped_geometry'] = intersecting_urban.geometry.intersection(zone_geom)
        
        # Filtra áreas onde a interseção é válida e não vazia
        valid_urban = intersecting_urban[~intersecting_urban['clipped_geometry'].is_empty]
        
        if not valid_urban.empty:
            # Encontra a maior área urbana (considerando apenas a parte dentro da zona)
            valid_urban['clipped_area'] = valid_urban['clipped_geometry'].area
            largest_urban = valid_urban.loc[valid_urban['clipped_area'].idxmax()]
            
            # Obtém o centróide da parte dentro da zona
            centroid = largest_urban['clipped_geometry'].centroid
        else:
            # Se não houver áreas urbanas válidas, usa o centróide da própria zona
            centroid = zone_geom.centroid
    else:
        # Se não houver interseção, usa o centróide da zona
        centroid = zone_geom.centroid
    
    return f"{centroid.x} {centroid.y}"

file_in_zonas = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\TEC\Shapefiles\BR_Municipios_2023.shp"
#file_in_zonas = r"D:\TTC\ProjetosAtivos\BIDS02\BIDS02\Media\AreasUrbanizadas2019_Brasil\zonas_peq.shp"
file_in_manchasurbanas = r"D:\TTC\ProjetosAtivos\BIDS02\BIDS02\Media\AreasUrbanizadas2019_Brasil\AU_2022_AreasUrbanizadas2019_Brasil.shp"

file_out_dbzonas = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\TEC\Shapefiles\BR_Municipios_2023_Centroidesv3.shp"
file_out_CSVzonas = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\TEC\Shapefiles\BR_Municipios_2023_Centroidesv3.csv"

db_zonas = gpd.read_file(file_in_zonas)
db_manchas = gpd.read_file(file_in_manchasurbanas)

db_zonas["centroide"] = db_zonas.apply(lambda x: get_centroid_position(x.geometry, db_manchas), axis=1)

#print(db_zonas.head(50))
#print(db_zonas.describe())

db_zonas.to_file(file_out_dbzonas,driver='ESRI Shapefile', index=False)

db_zonas["str_out"] = db_zonas.apply(lambda x: str('a* '+str(x["EMME_ZONE"])+' '+x["centroide"]+' 0 0 '+str(x["CD_MUN"])), axis=1)

#db_csv = db_zonas.loc[:,['EMME_ZONE','centroide']]
db_csv = db_zonas.loc[:,['str_out']]
db_csv.to_csv(file_out_CSVzonas, index=False)
