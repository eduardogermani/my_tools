#!/usr/bin/python2.5
# -*- coding: utf-8 -*-

from docx import Document
from docx.shared import Inches
from docx.enum.section import WD_ORIENT
import sqlite3
import os.path

conn = sqlite3.connect('setp25.s3db')
cursor = conn.cursor()
#cursor.execute("SELECT * FROM autos order by Empresa;")
cursor.execute("SELECT * FROM autos order by Empresa_Fantasia,Cod_Autos;")

empresatu = ''
primeiro = True

for linhaauto in cursor.fetchall():

    if linhaauto[6].rstrip() != empresatu:
        if not primeiro:
            document.save(empresatu+'.docx')
        else:
            primeiro = False

        document = Document()
        section = document.sections[-1]
        #section.orientation = WD_ORIENT.LANDSCAPE
        empresatu = linhaauto[6].rstrip()

    p=document.add_paragraph(linhaauto[8], style='Heading2')

    #p = document.add_paragraph(linhaauto[3])
    #p.add_run('bold').bold = True
    #p.add_run(' and some ')
    #p.add_run('italic.').italic = True

    #document.add_heading('Heading, level 1', level=1)
    #document.add_paragraph('Intense quote', style='IntenseQuote')

    #p=document.add_paragraph('Cod_Autos: ', style='ListBullet')
    #p.add_run(linhaauto[0]).bold = True
    #document.add_paragraph('Codigo: '+linhaauto[1], style='ListBullet')
    #document.add_paragraph('Digito: '+linhaauto[2], style='ListBullet')
    #document.add_paragraph('Nome_Linha: '+linhaauto[3], style='ListBullet')
    p=document.add_paragraph('Empresa: ', style='ListBullet')
    p.add_run(linhaauto[5]).bold = True
    p=document.add_paragraph('Servico: ', style='ListBullet')
    p.add_run(linhaauto[10]).bold = True
    #document.add_paragraph('Empresa_Fantasia: '+linhaauto[6], style='ListBullet')
    p=document.add_paragraph('Regional: ', style='ListBullet')
    p.add_run(linhaauto[7]).bold = True
    #document.add_paragraph('Autos: '+linhaauto[8], style='ListBullet')
    p=document.add_paragraph('Area_Operacao: ', style='ListBullet')
    p.add_run(linhaauto[9]).bold = True
    p=document.add_paragraph('Classificacao: ', style='ListBullet')
    p.add_run(linhaauto[11]).bold = True
    p=document.add_paragraph('Extensao: ', style='ListBullet')
    p.add_run(linhaauto[12]).bold = True
    p=document.add_paragraph('Mes de referencia: ', style='ListBullet')
    p.add_run(linhaauto[4]).bold = True
    p=document.add_paragraph('Frota_Alocada: ', style='ListBullet')
    p.add_run(linhaauto[13]).bold = True
    p=document.add_paragraph('Assento_MediaPorOnibus: ', style='ListBullet')
    p.add_run(linhaauto[14]).bold = True
    p=document.add_paragraph('Viagens_Ordinarias_Ida: ', style='ListBullet')
    p.add_run(linhaauto[15]).bold = True
    p=document.add_paragraph('Viagens_Ordinarias_Volta: ', style='ListBullet')
    p.add_run(linhaauto[16]).bold = True
    p=document.add_paragraph('Viagens_Extraordinarias_Ida: ', style='ListBullet')
    p.add_run(linhaauto[17]).bold = True
    p=document.add_paragraph('Viagens_Extraordinarias_Volta: ', style='ListBullet')
    p.add_run(linhaauto[18]).bold = True
    p=document.add_paragraph('arquivo: ', style='ListBullet')
    p.add_run(linhaauto[19]).bold = True

    #document.add_paragraph(
    #    'first item in ordered list', style='ListNumber'
    #)

    nomearq = linhaauto[0].rstrip()+'.png'
    #print(nomearq)
    if os.path.isfile(nomearq):
        #print("vai anexar")
        document.add_picture(nomearq) #, width=Inches(1.25))

    '''table = document.add_table(rows=1, cols=10)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Cod_Autos'
    hdr_cells[1].text = 'Codigo'
    hdr_cells[2].text = 'Digito'
    hdr_cells[3].text = 'Nome_Linha'
    hdr_cells[4].text = 'Mes'
    hdr_cells[5].text = 'Empresa'
    hdr_cells[6].text = 'Empresa_Fantasia'
    hdr_cells[7].text = 'Regional'
    hdr_cells[8].text = 'Autos'
    hdr_cells[9].text = 'Area_Operacao'
    row_cells = table.add_row().cells
    row_cells[0].text = linhaauto[0]
    row_cells[1].text = linhaauto[1]
    row_cells[2].text = linhaauto[2]
    row_cells[3].text = linhaauto[3]
    row_cells[4].text = linhaauto[4]
    row_cells[5].text = linhaauto[5]
    row_cells[6].text = linhaauto[6]
    row_cells[7].text = linhaauto[7]
    row_cells[8].text = linhaauto[8]
    row_cells[9].text = linhaauto[9]

    table2 = document.add_table(rows=1, cols=10)
    hdr_cells = table2.rows[0].cells
    hdr_cells[0].text = 'Servico'
    hdr_cells[1].text = 'Classificacao'
    hdr_cells[2].text = 'Extensao'
    hdr_cells[3].text = 'Frota_Alocada'
    hdr_cells[4].text = 'Assento_MediaPorOnibus'
    hdr_cells[5].text = 'Viagens_Ordinarias_Ida'
    hdr_cells[6].text = 'Viagens_Ordinarias_Volta'
    hdr_cells[7].text = 'Viagens_Extraordinarias_Ida'
    hdr_cells[8].text = 'Viagens_Extraordinarias_Volta'
    hdr_cells[9].text = 'arquivo'
    row_cells = table2.add_row().cells
    row_cells[0].text = linhaauto[10]
    row_cells[1].text = linhaauto[11]
    row_cells[2].text = linhaauto[12]
    row_cells[3].text = linhaauto[13]
    row_cells[4].text = linhaauto[14]
    row_cells[5].text = linhaauto[15]
    row_cells[6].text = linhaauto[16]
    row_cells[7].text = linhaauto[17]
    row_cells[8].text = linhaauto[18]
    row_cells[9].text = linhaauto[19]'''

    document.add_page_break()

document.save(empresatu+'.docx')
