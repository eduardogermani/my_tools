#!/usr/bin/python2.5
# -*- coding: cp1252 -*-
import tkinter as tk
from tkinter import filedialog as fd

my_w = tk.Tk()

fi = fd.askopenfile(mode ='r',title='Selecione o arquivo de entrada')
fo = fd.asksaveasfile(mode ='w',title='Selecione o arquivo de saida')

#fi = open(input("Input file name "), 'r+')
#fo = open(input("Output file name "), 'w')

for line in fi:
    fo.write(line.replace('\t',' '))
    #fo.write(line.replace(';',','))
fi.close()
fo.close()

my_w.mainloop()  # Keep the window open