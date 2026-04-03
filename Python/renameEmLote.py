# encoding: utf-8

import os

path = 'P:/SETP_27_Area4_Concessao-Bus-ARTESP/TECNICA/PDFs/Impressão/Sub1'

files = os.walk(path)

for dirs in files:
    dir=dirs[0]
    if dirs[2]:
        for file in dirs[2]:
            texto = ""
            #print dir,file
            if file.find("FICHA")>-1:
                texto = "10"
            elif (file.find("QTD.")>-1) or (file.find("QT.")>-1) or (file.find("QD.")>-1) or (file.find("QT ")>-1) or (file.find("QD ")>-1):
                if (file.find("IDA")>-1) or (file.find("ISA")>-1):
                    texto = "20"
                    if file.find("ÚTIL")>-1:
                        texto = "21"
                    elif file.find("SEGUNDA")>-1:
                        texto = "22"
                    elif file.find("TERÇA")>-1:
                        texto = "23"
                    elif file.find("QUARTA")>-1:
                        texto = "24"
                    elif file.find("QUINTA")>-1:
                        texto = "25"
                    elif file.find("SEXTA")>-1:
                        texto = "26"
                    elif file.find("SÁBADO")>-1:
                        texto = "27"
                    elif file.find("DOMINGO")>-1:
                        texto = "28"
                elif (file.find("VOLTA")>-1):
                    texto = "30"
                    if file.find("ÚTIL")>-1:
                        texto = "31"
                    elif file.find("SEGUNDA")>-1:
                        texto = "32"
                    elif file.find("TERÇA")>-1:
                        texto = "33"
                    elif file.find("QUARTA")>-1:
                        texto = "34"
                    elif file.find("QUINTA")>-1:
                        texto = "35"
                    elif file.find("SEXTA")>-1:
                        texto = "36"
                    elif file.find("SÁBADO")>-1:
                        texto = "37"
                    elif file.find("DOMINGO")>-1:
                        texto = "38"
            elif (file.find("DIAGRAM")>-1) or (file.find("DIAGRMA")>-1)or (file.find("DIAGAMA")>-1) or (file.find("DIAGARMA")>-1):
                texto = "40"
                if file.find("ÚTIL")>-1:
                    texto = "41"
                elif file.find("SEGUNDA")>-1:
                    texto = "42"
                elif file.find("TERÇA")>-1:
                    texto = "43"
                elif file.find("QUARTA")>-1:
                    texto = "44"
                elif file.find("QUINTA")>-1:
                    texto = "45"
                elif file.find("SEXTA")>-1:
                    texto = "46"
                elif file.find("SÁBADO")>-1:
                    texto = "47"
                elif file.find("DOMINGO")>-1:
                    texto = "48"
            elif (file.find("OPERADORES")>-1) or (file.find("OPRADORES")>-1)  or (file.find("OPERACIONAL")>-1):
                texto = "50"
                if file.find("ÚTIL")>-1:
                    texto = "51"
                elif file.find("SEGUNDA")>-1:
                    texto = "52"
                elif file.find("TERÇA")>-1:
                    texto = "53"
                elif file.find("QUARTA")>-1:
                    texto = "54"
                elif file.find("QUINTA")>-1:
                    texto = "55"
                elif file.find("SEXTA")>-1:
                    texto = "56"
                elif file.find("SÁBADO")>-1:
                    texto = "57"
                elif file.find("DOMINGO")>-1:
                    texto = "58"
            else:
                print dir,file
            if texto:
                novonome = file[:7]+"_"+texto+file[7:]
                os.rename(os.path.join(dir, file), os.path.join(dir, novonome))
