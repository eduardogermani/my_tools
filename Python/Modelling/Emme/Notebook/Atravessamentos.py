#Consulta a quantidade de atravessamentos de uma base de dados em csv
#presupoe que as matrizes de atravessamentos das 10 categorias estao nas matrizes mf20 a mf29
#o arquivo csv de entrada contem as pesquisas OD queserao acrescidas da coluna de numero de atravessamento.

# inicializacao
import inro.modeller as _m

modeller = _m.Modeller()
emmebank = modeller.emmebank
scenarioTGT = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario

dclas_mat = {"1-BAIXA_RENDA":"mf20","2-MEDIA_RENDA":"mf21","3-ALTA_RENDA":"mf22","4-BAIXA_FREQ":"mf23","5-2_3e_NR":"mf24","6-2_3e_R":"mf25","7-4_5e_NR":"mf26","8-4_5e_R":"mf27","9-6+e_NR":"mf28","10-6+e_R":"mf29"}
first=True

#carrega as matrizes de atravessamento para a memoria
dclas_Emmemat = {}
for classe in dclas_mat:
    mat_cab=emmebank.matrix(dclas_mat[classe])
    dclas_Emmemat[classe]=mat_cab.get_data()

#corre o banco de ods consultando as matrizes de atravessamento, e acrescenta uma coluna ao final de cada linha.    
with open(r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\OD_Atrav_sai.csv","w") as arqsai:
    with open(r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\OD_Atrav.csv","r") as arqent:
        for linha in arqent:
            if first:
                first=False
            else:
                AC,Seq,ZONA_ORIG,ZONA_DEST,VALIDO,CATEGORIA_10 = linha.split(";")
                atrav=0
                if VALIDO=="TRUE":
                    atrav=round(dclas_Emmemat[CATEGORIA_10.replace('\n','')].get(int(ZONA_ORIG),int(ZONA_DEST)))
                arqsai.write(linha.replace('\n','')+';'+str(atrav)+'\n')
                    