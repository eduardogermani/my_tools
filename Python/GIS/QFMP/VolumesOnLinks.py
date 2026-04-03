import geopandas as gpd
import pandas as pd
from tqdm import tqdm

path_network = r"C:\Users\egerm\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\Tab_220427\Shp\TesteEmme3.shp"
#path_gps_points = r"C:\Users\egerm\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\Tab_220427\TTS_Routes_sai.csv"

#open SHP file
network = gpd.read_file(path_network)
network.plot()

#Open csv file and georeferenciate it 
#pts = pd.read_csv(path_gps_points)
#points = gpd.GeoDataFrame(pts,geometry=gpd.points_from_xy(pts['longitudeMM'],pts['latitudeMM']) )

for ctg,feat in enumerate(network):
    print(feat)
    if ctg>10:
        exit



#save as ESRI Shapefile
#points.to_file(filename='', driver='ESRI Shapefile')
