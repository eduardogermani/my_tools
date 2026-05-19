#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
Devolve cópia de uma str substituindo os caracteres
acentuados pelos seus equivalentes não acentuados.

ATENÇÃO: carateres gráficos não ASCII e não alfa-numéricos,
tais como bullets, travessões, aspas assimétricas, etc.
são simplesmente removidos!

    >>> remover_acentos('[ACENTUAÇÃO] ç: áàãâä! éèêë? íìîï, óòõôö; úùûü.')
    '[ACENTUACAO] c: aaaaa! eeee? iiii, ooooo; uuuu.'

'''

from unicodedata import normalize

def remover_acentos(txt):
    return normalize('NFKD', txt).encode('ASCII','ignore').decode('ASCII')

if __name__ == '__main__':
    aen=open(input("Arquivo de entrada: "),"r")
    asa=open(input("Arquivo de saida:   "),"w")
    for linha in aen:
        strsemacento = remover_acentos(linha)
        asa.write(strsemacento)

aen.close()
asa.close()
