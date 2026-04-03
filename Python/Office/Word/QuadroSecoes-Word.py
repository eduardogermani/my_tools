# -*- coding: utf-8 -*-


from docx import Document
from docx.shared import Inches
from docx.enum.section import WD_ORIENT
import sqlite3
import os.path

conn = sqlite3.connect('RedeArea4.s3db')
#conn.text_factory = bytes
conn.text_factory = lambda x: str(x, 'latin1')
cursor_linhas = conn.cursor()
#cursor_linhas.execute("select * from RedeFutura where Autorizado = 'Não transporta passageiros' order by linha, Munic1, Munic2;")
cursor_linhas.execute("select * from RedeFutura where Seq>9128 order by linha, Munic1, Munic2;")

#document = Document()
document = Document('folha.docx')
section = document.sections[-1]
#section.orientation = WD_ORIENT.LANDSCAPE

mlinha=''
ctg=1
col=0
primeira=True
for linha in cursor_linhas.fetchall():
    if linha[1] == mlinha:
        if ctg>=20:
            col+=1
            ctg=0
            print( mlinha)
            msecaoatu[col] += linha[3]+" - "+linha[4]
        else:
            msecaoatu[col] += "\n"+linha[3]+" - "+linha[4]
   
        ctg+=1
    else:
        if not primeira:
            cabecalho = 'Consórcio SP4 | '+str(mlinha)+' | '+mnomelinha
            p=document.add_paragraph('', style='Normal')
            p=document.add_paragraph('', style='Normal')
            p.add_run('Quadro de seções autorizadas').bold = True
            p=document.add_paragraph(cabecalho, style='Normal')
            p=document.add_paragraph('', style='Normal')
            table = document.add_table(rows=1, cols=3)
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Seções'
            hdr_cells[1].text = 'Seções'
            hdr_cells[2].text = 'Seções'
            row_cells = table.add_row().cells
            row_cells[0].text = msecaoatu[0]
            row_cells[1].text = msecaoatu[1]
            row_cells[2].text = msecaoatu[2]
            document.add_page_break()
        else:
            primeira = False
        mlinha=linha[1]
        mnomelinha = linha[2]
        msecaoatu = [linha[3]+" - "+linha[4],'','']
        ctg=1
        col=0

document.save('demo.docx')