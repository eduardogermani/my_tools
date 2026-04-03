#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
'''Script para extrair resultados da rede da RMSP do Metro-SP.
TTC Engenharia de tráfego e de transportes
Eduardo Germani'''

import inro.modeller as _m
import inro.emme.desktop.app as _app
import inro.emme.desktop.worksheet as _worksheet
import time
import sys
import os

class TiraResultados(_m.Tool()):
    gera_pathdetails = _m.Attribute(bool)
    gera_imagens = _m.Attribute(bool)
    foldersai = _m.Attribute(str)
 
    modeller = _m.Modeller()
    desktop = modeller.desktop

    file=desktop.project.path
    global folder
    folder=os.path.dirname(file)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Tira resultados",
                     description="Script para extrair resultados da alocacao do cenario atual",
                     branding_text="METRO-SP")

        pb.add_checkbox("gera_pathdetails", title="Gerar resultados do PathDetails",
            label="Gera o path details e o analisa, gerando o arquivo de entrada para a planilha excel de resultados.")

        pb.add_checkbox("gera_imagens", title="Gerar imagens dos worksheets",
            label="Gera arquivos com imagens em mapa dos resultados da alocacao.")

        pb.add_select_file("foldersai", "directory", "*", folder,
            title="Pasta dos arquivos",note="Caminho da pasta para guardar os arquivos de saida.")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.gera_pathdetails, self.gera_imagens, self.foldersai)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Script executado com sucesso.")

    def __call__(self, gera_pathdetails, gera_imagens, foldersai):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioATU = modeller.scenario

        if not foldersai:
            foldersai = os.path.dirname(desktop.project_file_name())
        foldersai = foldersai.replace("\\", "/")

        # -----------------
        tempo = time.time()
        # ==================
        print "início da execução: ", time.ctime()
        # ------------------

        if gera_pathdetails:

            # ------------------
            # ------------------
            # ------------------
            print "Parte 1: Gera o path details",
            # ------------------
            # ------------------
            # ------------------
            tempotarefa = time.time()

            path_details = _m.Modeller().tool("inro.emme.transit_assignment.extended.path_details")

            spec = {
                        "type": "EXTENDED_TRANSIT_PATH_DETAILS",
                        "selected_paths": "ALL",
                        "details_to_output": {
                            "total_impedance": False,
                            "total_travel_times": False,
                            "times_and_costs": None,
                            "avg_boardings": False,
                            "distance": False
                        },
                        "items_for_paths": {
                            "zones": True,
                            "path_number": True,
                            "proportion": True,
                            "volume": True,
                            "details": False
                        },
                        "items_for_sub_paths": {
                            "nodes": True,
                            "mode": True,
                            "transit_line": True,
                            "aux_transit_sub_paths": True,
                            "details": False
                        },
                        "items_for_od_pairs": {
                            "zones": False,
                            "number_of_paths": False,
                            "demand": False,
                            "details": False
                        },
                        "analyzed_demand": None,
                        "constraint": None
                    }

            path_file = foldersai+"/path_details.txt"
            path_details(specification=spec, output_file=path_file)
            
            print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
            # ------------------
            # ------------------
            # ------------------
            print "Parte 2: Analisa o path details",
            # ------------------
            # ------------------
            # ------------------
            tempotarefa = time.time()

            out_file = foldersai+"/path_details_analysis.txt"

            c1ok, c2ok, c3ok = False, False, False
            with open(path_file) as f:
                vchain = {}  # dicionario para guardar resultados no formato: cadeia:[demanda]
                vestac = {}  # dicionario para guardar resultados no formato: estacao:[demanda]
                dresultado={}

                mtotal = 0
                for line in f:
                    # cabecalho
                    if line[:19] == "c orig dest pathnum":  # enche vetor cpviagem com os cabecalhos das variáveis de viagem
                        cpviagem = shlex.split(line)
                        cpviagem.remove("c")
                        cpviagem.remove("<aux.")
                        cpviagem.remove("transit>")
                        cpviagem.remove("<transit>")
                        try:
                            cpviagem.remove("(perceived)")
                        except ValueError:
                            pass
                        c1ok = True
                        # print(cpviagem)
                    elif line[:21] == "c      <aux. transit>":  # enche vetor cpspat com os cabecalhos das variáveis do modo a pé
                        cpspat = shlex.split(line[21:])
                        try:
                            cpspat.remove("(perceived)")
                        except ValueError:
                            pass
                        c2ok = True
                        # print(cpspat)   # ['mode', '-', 'node']
                    elif line[:16] == "c      <transit>":  # enche vetor cpsptr com os cabecalhos das variáveis dos modos de transporte colevivo
                        cpsptr = shlex.split(line[16:])
                        try:
                            cpsptr.remove("(perceived)")
                        except ValueError:
                            pass
                        c3ok = True
                        # print(cpsptr)   # ['mode', 'line', 'node']
                    # linha de dados
                    elif line[0] != "c" and len(line) > 1 and c1ok and c2ok and c3ok:
                        # schain = ""
                        mOD = []
                        mSubPath = []
                        a = shlex.split(line)  # tem que usar shlex por causa do espaco dentro das aspas (nome da linha)
                        # print("aOrig: ",a)
                        for item in range(len(cpviagem)):
                            mOD.append(a.pop(0))
                        while a:
                            mSubPath.append([])
                            if a[1] == "-":
                                for item in range(len(cpspat)):
                                    mSubPath[-1].append(a.pop(0))
                            else:
                                # schain += a[0]
                                for item in range(len(cpsptr)):
                                    mSubPath[-1].append(a.pop(0))
                        # print("a: ", a)
                        # print("mOD: ", mOD)             # ['2', '1', '1', '1', '0', '2']
                        # print("mSubPath: ", mSubPath)   # [['a', '-', '1046'], ['a', '-', '1'], ['b', '66a', '1042']]
                        mtotal += 1

                        # RELATORIOS
                        # Enche vetor com cadeias de modos
                        schain = ""
                        
                        #for trip in mSubPath:
                        modoant=['',0]
                        noant=''
                        estacant=''
                        mvolume=float(mOD[cpviagem.index("vol")].replace(',','.'))
                        qtdlin = 20 #quantidade de linhas de metro+cptm (para dimensionar vetor de saida)
                        qtddim = (2+(qtdlin*2))*2 #qutidade de colunas no vetor resultado (#linhas * 2 sentidos + lindeiro + Onibus)*2 (emb e desemb)
                        
                        #Embarques
                        for trip in mSubPath:
                            if trip[0] in ('m','M','r','R'):
                                #se nao tem o no da estacao no dicionario, cria
                                if not noant in dresultado:
                                    dresultado[noant] = [0]*qtddim
                                #se nao tem embarques em outros modos anteriormente, escreve no campo lindeiro
                                if not modoant[0]:
                                    #    #escreve no Metro/CPTM lindeiro
                                    dresultado[noant][0] += mvolume
                                else:
                                    if modoant[0] in ('m','M','r','R'):
                                        #escreve transferencia Metro/Cptm + numero da linha
                                        # determina o item da lista que vai guardar o resultado (sentido 3 ou 4 no primeiro digito, linha no digito 2 e 3)
                                        coluna = int(modoant[1][1:3])+(qtdlin*(modoant[1][0]=='4'))
                                        dresultado[noant][coluna] += mvolume
                                    else:
                                        #escreve onibus na ultima coluna
                                        dresultado[noant][qtdlin*2+1] += mvolume
                                modoant=[trip[0],trip[2][:3]]
                            elif trip[0] not in ('p','P'):
                                modoant=[trip[0],0]
                            noant=trip[2]

                        #Desembarques
                        modoant=['',0]  #modo, no
                        noant=''
                        estacant=''
                        for trip in mSubPath:
                            if trip[0] in ('m','M','r','R'):
                                #se nao tem o no da estacao no dicionario, cria
                                if not trip[2] in dresultado:
                                    dresultado[trip[2]] = [0]*qtddim
                                #se nao tem desembarques em outros modos anteriormente, guarda para ver se vai ter
                                if not modoant[0]:
                                    # guarda par ver se vai ter outro modo trilho, para entao ver em que coluna gravar.
                                    modoant=[trip[0],trip[2]]
                                else:
                                    #Se ja veio de transferencia, grava no resultado e atualiza o modoant
                                    if modoant[0] in ('m','M','r','R'):
                                        #escreve transferencia Metro/Cptm + numero da linha
                                        # determina o item da lista que vai guardar o resultado (sentido 3 ou 4 no primeiro digito, linha no digito 2 e 3)
                                        coluna = int(noant[1:3])+(qtdlin*(2+(noant[0]=='4'))+2)
                                        dresultado[modoant[1]][coluna] += mvolume
                                modoant=[trip[0],trip[2]]
                            elif (trip[0] not in ('p','P')) and modoant[0]:
                                #escreve onibus na ultima coluna
                                dresultado[modoant[1]][-1] += mvolume
                                modoant=['',0]
                            noant=trip[2]
                        if modoant[0]:
                            coluna = (qtdlin*2+2)
                            dresultado[modoant[1]][coluna] += mvolume
                            

            # Grava arquivo de saida com cadeias de modos

            '''
            '''
            with open(out_file, 'w') as f:
                for item in dresultado:
                    #f.write("{no};{valor}\n".format(no = item, valor = dresultado[item]))
                    f.write(item)
                    for valor in dresultado[item]:
                        f.write(";"+str(valor))
                    f.write("\n")

        if gera_imagens:

            print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
            # ------------------
            # ------------------
            # ------------------
            print "Parte 3: Gera imagens dos worksheets",
            # ------------------
            # ------------------
            # ------------------
            tempotarefa = time.time()

            root_worksheet_folder = desktop.root_worksheet_folder()
            worksheet_path = ["VisaoGeralTC"]
            worksheet_item = root_worksheet_folder.find_item(worksheet_path)
            worksheet_item_ws = worksheet_item.open()
            try:
                root_view_f = desktop.root_view_folder()
                user_view = root_view_f.find_item(["VisaoGeral"])
                _worksheet.set_worksheet_view(worksheet_item_ws, user_view)
            except:
                worksheet_item_ws.full_view()

            #project_directory = os.path.dirname(desktop.project_file_name())
            #export_path = os.path.join(project_directory, "Output").replace("\\", "/")

            out_file = foldersai+"/path_details_analysis.txt"

            if not os.path.exists(foldersai):
                os.mkdir(foldersai)
            image_filepath = os.path.join(foldersai, "VisaoGeral.png")
            worksheet_item_ws.save_as_image(image_filepath, size=(800, 600))

        print "Fim da execucao. Tempo total decorrido: ", "%0.2f" % ((time.time()-tempo)/60), "min"
        # ------------------