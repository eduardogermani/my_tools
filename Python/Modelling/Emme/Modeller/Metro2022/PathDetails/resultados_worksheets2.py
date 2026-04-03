#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
'''Script para extrair resultados da rede da RMSP do Metro-SP.
TTC Engenharia de tráfego e de transportes
Eduardo Germani e Luis Arruda'''

import inro.modeller as _m
import inro.emme.desktop.app as _app
import inro.emme.desktop.worksheet as _worksheet
import shlex
import datetime
import time
import sys
import os

class TiraResultados(_m.Tool()):
    gera_pathdetails = _m.Attribute(bool)
    gera_imagens = _m.Attribute(bool)
    foldersai = _m.Attribute(str)
    linha_especifica_boo = _m.Attribute(bool)
    linha_especifica_str = _m.Attribute(str)

    def __init__(self):
        modeller = _m.Modeller()
        desktop = modeller.desktop
        
        file=desktop.project.path
        #global folder
        self.out_file = ""
        self.folder=os.path.dirname(file) 
        
        # Enche vetor com nomes das linhas de metro (ex. L01, L02, etc)
        scenario_resul = _m.Modeller().desktop.data_explorer().primary_scenario.core_scenario
        network = scenario_resul.get_network()
        linhas = []
        for line in network.transit_lines():
            if line.mode.id in ["m","M"]:
                linhas.append(str(line.id[:3]))
        #tira nomes duplicados
        linhas = list(set(linhas))
        
        #print linhas

        #global strlinhas
        strlinhas = ",".join(linhas)
        #print "String de linhas", strlinhas
        self.linha_especifica_str = strlinhas

    def page(self):
    
        pb = _m.ToolPageBuilder(self, title="Tira resultados",
                     description="Script para extrair resultados da alocacao do cenario atual",
                     branding_text="METRO-SP")

        pb.add_checkbox("gera_pathdetails", title="Gerar resultados do PathDetails",
            label="Gera o path details e o analisa, gerando o arquivo de entrada para a planilha excel de resultados.")

        pb.add_checkbox("gera_imagens", title="Gerar imagens dos worksheets",
            label="Gera arquivos com imagens em mapa dos resultados da alocacao.")

        pb.add_select_file("foldersai", "directory", "*", self.folder,
            title="Pasta dos arquivos",note="Caminho da pasta para guardar os arquivos de saida.")
            
        pb.add_text_box("linha_especifica_str", 1000, multi_line=True, title='Lista de linhas', note='Conjunto dos tres primeiros digitos das linhas de interesse, separados por virgula' )
        

        pb.add_html("""
<script type="text/javascript">
    $(document).ready(function()
    {
        $("#gera_imagens").bind("change", function()
        {
            var checked = $(this).prop("checked");
            $("#linha_especifica_str")
                .closest("div.t_element").toggle(checked);
        }).trigger("change");
    });
</script>""")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.gera_pathdetails, self.gera_imagens, self.foldersai, self.linha_especifica_str)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Script executado com sucesso. Arquivo de analise criado com o nome de " + self.out_file)

    def __call__(self, gera_pathdetails, gera_imagens, foldersai, linha_especifica_str):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioATU = modeller.scenario
        desktop = modeller.desktop
        
        if not foldersai:
            foldersai = os.path.dirname(desktop.project_file_name())
        foldersai = foldersai.replace("\\", "/")

        # -----------------
        tempo = time.time()
        # ==================
        print "início da execução: ", time.ctime()
        # ------------------
        tempotarefa = time.time()

        if gera_pathdetails:

            # ------------------
            # ------------------
            # ------------------
            print "Parte 1: Gera o path details",
            # ------------------
            # ------------------
            # ------------------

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
            if os.path.isfile(path_file):
                os.remove(path_file)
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

            strdt = datetime.datetime.now().strftime('%d_%m_%y-%H-%M-%S')
            out_file = foldersai+"/path_details_analysis"+strdt+".txt"

            c1ok, c2ok, c3ok = False, False, False
            with open(path_file) as f:
                vchain = {}  # dicionario para guardar resultados no formato: cadeia:[demanda]
                dresultado={}

                mtotal = 0
                musuarios_metro = 0
                musutc = 0  #quantidade de usuarios de TC (matriz)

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
                        qtdlin = 30 #quantidade de linhas de metro+cptm (para dimensionar vetor de saida)
                        qtddim = (2+(qtdlin*2))*2 #qutidade de colunas no vetor resultado (#linhas * 2 sentidos + lindeiro + Onibus)*2 (emb e desemb)
                        
                        tem_metro = False
                        #Embarques
                        for trip in mSubPath:
                            if trip[0] in ('m','M'):
                                tem_metro = True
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
                        if tem_metro:
                            musuarios_metro += mvolume
                        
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
                        musutc += mvolume


            # CALCULA INDICADORES
            
            #matriz de resultados:
            #
            # Modal      Veic/Pax     *km      *hr
            # TI
            #modo_Metro
            #modo_MetroLeve
            #modo_Trem
            #modo_SPTrans
            #modo_EMTU
            #modo_DemaisMun 
            mresul_ind = [ [ 0 for i in range(4) ] for j in range(7) ]
            mresul_ind[0][0]="TI"
            mresul_ind[1][0]="Metro"
            mresul_ind[2][0]="MetroLeve"
            mresul_ind[3][0]="Trem"
            mresul_ind[4][0]="SPTrans"
            mresul_ind[5][0]="EMTU"
            mresul_ind[6][0]="DemaisMun"
            
            network = scenarioATU.get_network()

            # calcula Veiculos, veic*km e veic*h do Transporte Individual
            if not scenarioATU.has_traffic_results:
                print("ERRO! Cenario sem alocação de transporte individual")
            else:
                mveic = 0
                mveickm = 0
                mveichr = 0
                #musutc = 0
                for link in network.links():
                    if not(link.i_node.is_centroid or link.j_node.is_centroid):
                        mveickm += link.auto_volume * link.length
                        mveichr += link.auto_volume * link.auto_time /60
                    else:
                        mveic += link.auto_volume
                        #musutc += link.aux_transit_volume
                mresul_ind[0][1] = mveic/2
                #musutc = musutc/2
                mresul_ind[0][2] = mveickm
                mresul_ind[0][3] = mveichr
                
            # calcula Passageiros (embarques), pass.*km e pass.*h do Transporte Coletivo
            '''modo_trilhos = set([network.mode('t'),network.mode('T'),network.mode('m'),network.mode('M')])
            dModais = {
            modo_Metro : set([network.mode('m'),network.mode('M')]),
            modo_Trem : set([network.mode('t'),network.mode('T')]),
            modo_SPTrans : set([network.mode('b')]),
            modo_EMTU : set([network.mode('e')]),
            modo_DemaisMun = set([network.mode('o'),network.mode('w'),network.mode('x'),network.mode('y'),network.mode('z')])}'''

            modo_Metro = "mM"
            modo_Trem = "rR"
            modo_SPTrans = "b"
            modo_EMTU = "e"
            modo_DemaisMun = "owxyz"
            
            for linha in network.transit_lines():
                mpax = 0
                mpaxkm = 0
                mpaxhr = 0
                for segmt in linha.segments(include_hidden=False):
                    mpax += segmt["transit_boardings"]
                    mpaxkm += segmt["transit_volume"]*segmt.link["length"]
                    mpaxhr += segmt["transit_volume"]*segmt["transit_time"]/60

                if (linha.mode.id in modo_Metro):
                    if linha.id[:3] in ["L15", "L17"]: 
                        mresul_ind[2][1] += mpax    #Metro Leve
                        mresul_ind[2][2] += mpaxkm
                        mresul_ind[2][3] += mpaxhr
                    else:    
                        mresul_ind[1][1] += mpax    #Metro
                        mresul_ind[1][2] += mpaxkm
                        mresul_ind[1][3] += mpaxhr
                elif (linha.mode.id in modo_Trem):
                        mresul_ind[3][1] += mpax
                        mresul_ind[3][2] += mpaxkm
                        mresul_ind[3][3] += mpaxhr
                elif (linha.mode.id in modo_SPTrans):
                        mresul_ind[4][1] += mpax
                        mresul_ind[4][2] += mpaxkm
                        mresul_ind[4][3] += mpaxhr
                elif (linha.mode.id in modo_EMTU):
                        mresul_ind[5][1] += mpax
                        mresul_ind[5][2] += mpaxkm
                        mresul_ind[5][3] += mpaxhr
                elif (linha.mode.id in modo_DemaisMun):
                        mresul_ind[6][1] += mpax
                        mresul_ind[6][2] += mpaxkm
                        mresul_ind[6][3] += mpaxhr


             # Grava arquivo de saida com cadeias de modos

            with open(out_file, 'w') as f:
                for item in dresultado:
                    #f.write("{no};{valor}\n".format(no = item, valor = dresultado[item]))
                    f.write(item)
                    for valor in dresultado[item]:
                        f.write(";"+str(valor))
                    f.write("\n")
           
                for item in mresul_ind:
                    texto="#indicadores;"+item[0]+";"+str(item[1])+";"+str(item[2])+";"+str(item[3])+"\n"
                    f.write(texto)
                f.write("#indicadores;Usuarios_metro;"+str(musuarios_metro)+"\n")
                f.write("#indicadores;Usuarios_tc;"+str(musutc)+"\n")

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
            worksheet_visao_geral = worksheet_item.open()
            try:
                root_view_f = desktop.root_view_folder()
                user_view = root_view_f.find_item(["VisaoGeral"])
                _worksheet.set_worksheet_view(worksheet_visao_geral, user_view)
            except:
                worksheet_visao_geral.full_view()

            wslayer = worksheet_visao_geral.layer(layer_name="Metro")
            wslayer.par("Scale").set(2000.)

            #project_directory = os.path.dirname(desktop.project_file_name())
            #export_path = os.path.join(project_directory, "Output").replace("\\", "/")

            out_file = foldersai+"/path_details_analysis.txt"

            if not os.path.exists(foldersai):
                os.mkdir(foldersai)
            strdt = datetime.datetime.now().strftime('%d_%m_%y-%H-%M-%S')
            image_filepath = os.path.join(foldersai, "VisaoGeral-"+strdt+".png")
            worksheet_visao_geral.save_as_image(image_filepath, size=(800, 600))         

            #Worksheets com vistas de linhas e carregamentos totais

            linhas = linha_especifica_str.replace(" ","").split(",")

            root_worksheet_folder = desktop.root_worksheet_folder()
            worksheet_path = ["CarregamentoSelect"]
            worksheet_item = root_worksheet_folder.find_item(worksheet_path)
            worksheet_carr_select = worksheet_item.open() 

            root_worksheet_folder = desktop.root_worksheet_folder()
            worksheet_path = ["CarregamentoOnibus"]
            worksheet_item = root_worksheet_folder.find_item(worksheet_path)
            worksheet_carr_onibus = worksheet_item.open()            

            root_worksheet_folder = desktop.root_worksheet_folder()
            worksheet_path = ["CarregamentoTrilhos"]
            worksheet_item = root_worksheet_folder.find_item(worksheet_path)
            worksheet_carr_trilhos = worksheet_item.open()                 

            for line in linhas:

                wslayer = worksheet_visao_geral.layer(layer_name="Metro")
                wslayer.par("Scale").set(1000.)

                try:
                    root_view_f = desktop.root_view_folder()
                    user_view = root_view_f.find_item([line])
                    _worksheet.set_worksheet_view(worksheet_visao_geral, user_view)
                except:
                    worksheet_visao_geral.full_view()
                strdt = datetime.datetime.now().strftime('%d_%m_%y-%H-%M-%S')
                image_filepath = os.path.join(foldersai, "CarregamentoTotal-"+line+"-"+strdt+".png")
                worksheet_visao_geral.save_as_image(image_filepath, size=(800, 600))

                z_tsel = _m.Modeller().tool("inro.emme.network_calculation.network_calculator")
                spec_ztsel = {
                                  "result": "@tsel",
                                  "expression": "0",
                                  "aggregation": None,
                                  "selections": {
                                      "transit_line": "all"
                                  },
                                  "type": "NETWORK_CALCULATION"
                              }
                z_tsel(specification=spec_ztsel)

                sel_line = _m.Modeller().tool("inro.emme.network_calculation.network_calculator")
                spec_sel_line = {
                                     "result": "@tsel",
                                     "expression": "1",
                                     "aggregation": None,
                                     "selections": {
                                         "transit_line": "line="+line+"___________"
                                     },
                                     "type": "NETWORK_CALCULATION"
                                 }
                sel_line(specification=spec_sel_line)

                select = _m.Modeller().tool("inro.emme.transit_assignment.extended.path_based_analysis")
                spec_select = {
                                   "portion_of_path": "COMPLETE",
                                   "trip_components": {
                                       "in_vehicle": None,
                                       "aux_transit": None,
                                       "initial_boarding": "@tsel",
                                       "transfer_boarding": "@tsel",
                                       "transfer_alighting": None,
                                       "final_alighting": None
                                   },
                                   "path_operator": "+",
                                   "path_selection_threshold": {
                                       "lower": 1,
                                       "upper": 1
                                   },
                                   "path_to_od_aggregation": None,
                                   "constraint": None,
                                   "analyzed_demand": None,
                                   "results_from_retained_paths": {
                                       "paths_to_retain": "SELECTED",
                                       "transit_volumes": "@svoltr",
                                       "aux_transit_volumes": "@ltmp"
                                   },
                                   "path_to_od_statistics": None,
                                   "path_details": None,
                                   "type": "EXTENDED_TRANSIT_PATH_ANALYSIS"
                               }
                select(specification=spec_select)
                
                if desktop.refresh_needed():              
                    desktop.refresh_data()

                filter = "line~\""+line+"\""
                wslayer = worksheet_carr_onibus.layer(layer_name="Metro")
                wslayer.par("LineFilter").set(filter)   
                wslayer.par("Scale").set(1000.)
                
                wslayer_onibus = worksheet_carr_onibus.layer(layer_name="SPTrans")
                wslayer_onibus.par("Scale").set(250.)
                
                wslayer = worksheet_carr_trilhos.layer(layer_name="Metro")
                wslayer.par("Scale").set(1000.)
                
                wslayer = worksheet_carr_select.layer(layer_name="Metro")
                wslayer.par("Scale").set(1000.)                

                try:
                    root_view_f = desktop.root_view_folder()
                    user_view = root_view_f.find_item([line])
                    _worksheet.set_worksheet_view(worksheet_carr_select, user_view)
                except:
                    worksheet_carr_select.full_view()
                strdt = datetime.datetime.now().strftime('%d_%m_%y-%H-%M-%S')
                image_filepath = os.path.join(foldersai, "CarregamentoSelect-"+line+"-"+strdt+".png")
                worksheet_carr_select.save_as_image(image_filepath, size=(800, 600))
               
                try:
                    root_view_f = desktop.root_view_folder()
                    user_view = root_view_f.find_item([line])
                    _worksheet.set_worksheet_view(worksheet_carr_onibus, user_view)
                except:
                    worksheet_carr_onibus.full_view()
                strdt = datetime.datetime.now().strftime('%d_%m_%y-%H-%M-%S')
                image_filepath = os.path.join(foldersai, "CarregamentoOnibus-"+line+"-"+strdt+".png")
                worksheet_carr_onibus.save_as_image(image_filepath, size=(800, 600))
                
                try:
                    root_view_f = desktop.root_view_folder()
                    user_view = root_view_f.find_item([line])
                    _worksheet.set_worksheet_view(worksheet_carr_trilhos, user_view)
                except:
                    worksheet_carr_trilhos.full_view()
                strdt = datetime.datetime.now().strftime('%d_%m_%y-%H-%M-%S')
                image_filepath = os.path.join(foldersai, "CarregamentoTrilhos-"+line+"-"+strdt+".png")
                worksheet_carr_trilhos.save_as_image(image_filepath, size=(800, 600))
            
            worksheet_visao_geral.close()
            worksheet_carr_select.close()            
            worksheet_carr_onibus.close()
            worksheet_carr_trilhos.close()

        print "Fim da execucao. Tempo total decorrido: ", "%0.2f" % ((time.time()-tempo)/60), "min"
        print "Arquivo de análise gerado: " + out_file
        # ------------------