#Programa que faz o carregamento de uma matriz estacao X estacao
# entrada: matriz estacao X estacao (no programa abaixo)
# saida: vetores por trecho entre estacoes (sentidos ida e volta

mat=[[0,176,273,107,4,2,1,4,7],
     [154,0,0,9,0,2,0,0,1],
     [508,0,0,85,1,3,0,13,21],
     [121,6,69,0,539,195,38,237,979],
     [6,0,1,247,0,205,7,47,35],
     [4,1,2,136,101,0,42,78,72],
     [2,0,0,29,20,64,0,164,77],
     [7,0,9,185,36,86,157,0,856],
     [12,1,10,515,26,53,56,565,0]]

mat=[[0,1191,2148,1408,54,27,19,132,94],
    [1004,0,0,124,0,22,0,21,8],
    [769,0,0,2266,19,43,0,713,135],
    [879,6,1911,0,906,656,513,3356,6081],
    [57,0,19,2549,0,73,97,813,308],
    [33,25,51,1446,778,0,509,757,511],
    [19,0,0,523,257,811,0,1418,600],
    [57,0,196,3947,587,480,644,0,6583],
    [109,8,139,6123,316,487,547,6320,0]]


#mat=[[0,2,3,4],
#     [5,0,7,8],
#     [9,10,0,12],
#    [13,14,15,0]]

#print(mat)
n = len(mat)
#print(n)
trechoIda = [0]*(n-1)
trechoVol = [0]*(n-1)

for O in range(n):
    for D in range(n):
        if O<D:
            #print (O,D)
            for j in range(n-1):
                if (j>=O and (j+1)<=D):
                    trechoIda[j]+=mat[O][D]
                    #print(O,D,j, mat[O][D], trechoIda)
        if O>D:
            #print (O,D)
            for j in range(n-1):
                if (j>=D and (j+1)<=O):
                    trechoVol[j]+=mat[O][D]
                    #print(O,D,j, mat[O][D], trechoVol)

print(trechoIda)
print(trechoVol)