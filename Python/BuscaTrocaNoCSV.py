#!/usr/bin/python2.5
# -*- coding: cp1252 -*-
import tkinter as tk
from tkinter import filedialog as fd

my_w = tk.Tk()

fi = fd.askopenfile(mode ='r',title='Selecione o arquivo de entrada')
fo = fd.asksaveasfile(mode ='w',title='Selecione o arquivo de saida')

dBuscaTroca = {"Aluminio":"Aluminio",
"Aluminío":"Aluminio",
"Aluminio Leste":"Aluminio",
"Aracoiaba":"Aracoiaba",
"Araçoiaba":"Aracoiaba",
"Araçoiaba L":"Aracoiaba",
"Aracoiaba Leste":"Aracoiaba",
"Araçoiaba O":"Aracoiaba",
"Aracoiaba Oeste":"Aracoiaba",
"Aracoiabaleste":"Aracoiaba",
"AracoiabaOeste":"Aracoiaba",
"Barueri  Leste":"Barueri",
"Caçapava":"Cacapava",
"Igaratá":"Igarata",
"Itapevi  Oeste":"Itapevi",
"Jundiaí":"Jundiai",
"Limeira-A Norte":"Limeira_A norte",
"Limeira-A Sul":"Limeira_A Sul",
"Limeira-B Norte":"Limeira_B Norte",
"Limeira-B Sul":"Limeira_B Sul",
"Deza Odessa Norte":"Nova Odessa Norte",
"DezaOdessa Norte":"Nova Odessa Norte",
"NovaOdessa Norte":"Nova Odessa Norte",
"Deza Odessa Sul":"Nova Odessa Sul",
"DezaOdessa Sul":"Nova Odessa Sul",
"NovaOdessa Sul":"Nova Odessa Sul",
"Osasco Oeste":"Osasco",
"P01- Raimundo":"P01 - Raimundo",
"P01.":"P01 - Raimundo",
"P02 - Band Interna":"P02 - Band. Interna",
"P02- Band. Interna":"P02 - Band. Interna",
"P02.":"P02 - Band. Interna",
"P03 - Band Externa":"P03 - Band. Externa",
"P03- Band. Externa":"P03 - Band. Externa",
"P03.":"P03 - Band. Externa",
"P04 - Anhang Interna Sul":"P04 - Anhang. Interna Sul",
"P04- Anhang. Interna Sul":"P04 - Anhang. Interna Sul",
"P04.":"P04 - Anhang. Interna Sul",
"P05 - Anhang Interna Norte":"P05 - Anhang. Interna Norte",
"P05- Anhang. Interna Norte":"P05 - Anhang. Interna Norte",
"P05.":"P05 - Anhang. Interna Norte",
"P06 - Anhang Externa":"P06 - Anhang. Externa",
"P06- Anhang. Externa":"P06 - Anhang. Externa",
"P06.":"P06 - Anhang. Externa",
"P07 - Castelo Interna":"P07 - Castelo Interna",
"P07- Castelo Interna":"P07 - Castelo Interna",
"P07.":"P07 - Castelo Interna",
"P08 - Castelo Externa":"P08 - Castelo Externa",
"P08- Castelo Externa":"P08 - Castelo Externa",
"P08.":"P08 - Castelo Externa",
"P09 - Padroeira Interna":"P09 - Padroeira Interna",
"P09- Padroeira Interna":"P09 - Padroeira Interna",
"P09.":"P09 - Padroeira Interna",
"P10- Padroeira Externa":"P10 - Padroeira Externa",
"P10.":"P10 - Padroeira Externa",
"P11- Raposo Interna":"P11 - Raposo Interna",
"P11.":"P11 - Raposo Interna",
"P12- Raposo Externa":"P12 - Raposo Externa",
"P12.":"P12 - Raposo Externa",
"P13 - Régis":"P13 - Regis",
"P13- Régis":"P13 - Regis",
"P13.":"P13 - Regis",
"P6E Ribeirão Pires, km 87":"P6E Ribeirao Pires, km 87",
"P6I Riberão Pires,Km 87+940":"P6I Riberao Pires,Km 87+940",
"P7 Mauá, Km 03":"P7 Maua, Km 03",
"P7 Mauá, Km 04":"P7 Maua, Km 04",
"Praça 6E - Ribeirão Pires Externa":"Praça 6E - Ribeirao Pires Externa",
"Praça 6I - Ribeirão Pires Interna":"Praça 6I - Ribeirao Pires Interna",
"Praça 7E - Ribeirão Pires Sul":"Praça 7E - Ribeirao Pires Sul",
"Praça 7L - Ribeirão Pires Leste":"Praça 7L - Ribeirao Pires Leste",
"São José dos Campos":"Sao Jose dos Campos",
"São Roque":"Sao Roque",
"Sao Roque Oeste":"Sao Roque",
"SaoRoque":"Sao Roque",
"São Vicente":"Sao Vicente",
"SuAbré Norte":"Sumare Norte",
"SuJulé Norte":"Sumare Norte",
"SuJuné Norte":"Sumare Norte",
"SuMaié Norte":"Sumare Norte",
"Sumaré Norte":"Sumare Norte",
"SuAbré Sul":"Sumare Sul",
"SuJulé Sul":"Sumare Sul",
"SuJuné Sul":"Sumare Sul",
"SuMaié Sul":"Sumare Sul",
"Sumaré Sul":"Sumare Sul",
}


for line in fi:
    vlinha = line.split(",")
    if vlinha[3] in dBuscaTroca:
        vlinha[3] = dBuscaTroca[vlinha[3]]
    fo.write(",".join(vlinha))
fi.close()
fo.close()

my_w.mainloop()  # Keep the window open