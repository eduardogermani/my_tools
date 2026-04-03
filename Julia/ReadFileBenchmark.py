from datetime import datetime
f=open("D:/tmp/lixo1/PD23","r")

start_time =datetime.now()
numchar=0
numlines=0
for s in f:
    numchar+=len(s)
    numlines += 1
f.close()

print("Linhas: ",numlines, " Caracteres:", numchar)
elapsed_time=datetime.now() - start_time
print("Tempo decorrido: ",elapsed_time)
