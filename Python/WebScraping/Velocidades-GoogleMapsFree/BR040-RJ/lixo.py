import time
from datetime import datetime

def tempo_de_espera(subdivisao_hora):
    #Calcula o tempo de espera para a proxima consulta
    #parametro: subdivisao_hora: numero de consultas por hora (1=hora cheia, 2: 30 min, 4: 15 min, etc.)
    if subdivisao_hora in (1,2,4,6,12,30,60):
        timenow = datetime.now()
        print(timenow)
        #espera_seg = (3600/subdivisao_hora)-(timenow.minute*60)-timenow.second
        segundos_do_periodo = (3600/subdivisao_hora)
        segundos_now = (timenow.minute*60)+timenow.second
        subdiv_atu = int(segundos_now/segundos_do_periodo)+1
        espera_seg = subdiv_atu*segundos_do_periodo - segundos_now
        return espera_seg
    else:
        return -1

print(tempo_de_espera(1))