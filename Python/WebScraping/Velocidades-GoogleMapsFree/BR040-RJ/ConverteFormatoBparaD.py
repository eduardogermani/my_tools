def str2min(strhm):
    #recebe uma str que pode ser algo como "30 min" ou "1h 1min" ou "1h7m" ou "1h", e retorna "XX min"
    hora=0
    min=0
    strhm = strhm.replace("","").replace("min","m") 

    if "h" in strhm:
        lstr = strhm.split("h")
        hora = int(lstr[0])
        if "m" in strhm:   #se tem h e min
            lstr = lstr[1].split("m")
            min = int(lstr[0])
        return (hora*60)+min    #retorna o total em min
    else:
        if "m" in strhm: #se tem apenas min
            lstr = strhm.split("m")
            return int(lstr[0])
        
with open(r'LogVelocidadesv3a.txt', 'r', encoding="utf-8") as f:
    with open(r'LogVelocidadesv3d.txt', 'w', encoding="utf-8") as f2:
        for line in f:
            ln = line.split(",")
            ln[2] = str2min(ln[2])
            f2.write(ln[0]+","+ln[1]+","+str(ln[2])+"\n")
