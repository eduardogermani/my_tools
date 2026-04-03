'''a=[2000,2010,2020,2025,2030,2035,2040]
b=2025

posnum = next(x[0] for x in enumerate(a) if x[1] > b)
print(a[posnum-1],b,a[posnum])

#INTERPOLA
def interpolation(d, x):
    output = d[0][1] + (x - d[0][0]) * ((d[1][1] - d[0][1])/(d[1][0] - d[0][0]))

    output2 = d[0][1] * ((d[1][1] / d[0][1])**( (x - d[0][0]) / (d[1][0] - d[0][0])))

    otp = (output,output2)

    return otp

# Driver Code
data=[[2019, 12124],[2029, 15700]]
year_x=2027

print("Population on year {} is".format(year_x),
             interpolation(data, year_x))

x={1:"a", 2:"b", 3:"c"}
y={1:"d", 2:"e", 3:"f"}

v=("x","y")
dict={}
for att in v:
    print(vars()[att][2])
    dict[att]=
'''

'''class Teste():
    def soma(self,x,y): 
        return x+y
    def __init__(self) -> None:
        print(self.soma(1,2))

a=Teste()'''
import geopandas as gpd

dnode = {}
last_used = 10000

gdf = gpd.read_file(r"D:\TTC\ProjetosAtivos\QFMP\ShapeFiles\Visum\Digos_node.SHP")
gdf = gdf.reset_index()

#print(gdf.head)


for index, row in gdf.iterrows():
    if row['NO'] not in dnode:
        # find next available number
        while True:
            if last_used in dnode.values():
                last_used +=1
            else:
                break
        #print(last_used)
        dnode[row['NO']] = last_used

gdf['NO'] = gdf["NO"].apply(lambda x: dnode.get(x))

gdflnk = gpd.read_file(r"D:\TTC\ProjetosAtivos\QFMP\ShapeFiles\Visum\Digos_link.SHP")

gdflnk['FROMNODENO'] = gdflnk["FROMNODENO"].apply(lambda x: dnode.get(x))
gdflnk['TONODENO'] = gdflnk["TONODENO"].apply(lambda x: dnode.get(x))

gdf.to_file(r"D:\TTC\ProjetosAtivos\QFMP\ShapeFiles\Visum\DD_Digos_node.SHP")
gdflnk.to_file(r"D:\TTC\ProjetosAtivos\QFMP\ShapeFiles\Visum\DD_Digos_link.SHP")

print(gdf.head)
print("Fim da execucao")