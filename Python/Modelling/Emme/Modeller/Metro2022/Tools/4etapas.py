#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
'''Script para executar as etapas - Geração de viagens, Distribuicao, divisao modal e Alocacao.
TTC Engenharia de tráfego e de transportes
Eduardo Germani'''

import inro.modeller as _m
import inro.emme.desktop.app as _app
import time
import sys



class QuatroEtapas(_m.Tool()):
    cenario_rede = _m.Attribute(_m.InstanceType)
    spec_ti = _m.Attribute(str)
    spec_tc = _m.Attribute(str)
    ano_cresc = _m.Attribute(int)
    cenario_cresc = _m.Attribute(str)
    #ano_ger = _m.Attribute(int)
    #ano_dis = _m.Attribute(int)
    ano_cresc_dm = _m.Attribute(int)
    mat_cg_ti = _m.Attribute(str)
    mat_cg_tc = _m.Attribute(str)
    mat_ti_resul = _m.Attribute(int)
    mat_tc_resul = _m.Attribute(int)
    sobrescrever_defaults = _m.Attribute(bool)

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Executa o modelo quatro etapas",
                     description="Roda modelo completo de viagens",
                     branding_text="METRO-SP")

        pb.add_select_scenario(tool_attribute_name="cenario_rede", 
            title="Selecione o cenario", note='Este cenario sera alocado', allow_none=False)

        #pb.add_sola_traffic_assignment_spec(tool_attribute_name="spec_ti", default_path='', title='Parametros da alocacao de TI', note='Entre com o arquivo spec da alocacao SOLA de TI')
        pb.add_checkbox("spec_ti", title="Aloca TI?",
            label="Informa se deve alocar o TI")

        #pb.add_extended_transit_assignment_spec(tool_attribute_name="spec_tc", default_path='', title='Parametros da alocacao de TC', note='Entre com o arquivo spec da alocacao Extendida de TC')
        pb.add_checkbox("spec_tc", title="Aloca TC?",
            label="Informa se deve alocar o TC")

        pb.add_select(tool_attribute_name="ano_cresc",
            title="Ano da projecao",
            keyvalues=[("2017",2017),("2020",2020),("2025",2025),
                       ("2030",2030),("2035",2035),("2040",2040)])

        pb.add_select(tool_attribute_name="cenario_cresc",
            title="Cenario da projecao",
            keyvalues=[("Otimista","Otimista"),("Medio","Medio"),("Pessimista","Pessimista"),("Pessimista2","Pessimista2")])

        pb.add_checkbox("sobrescrever_defaults", title="Alterar defaults",
            label="Se especificados, os campos abaixo serao usados no lugar dos defaults")

        #pb.add_select(tool_attribute_name="ano_ger",
        #    title="GERACAO: Ano da projecao socioeconomica", note="opcional, se vazio usa o ano da projecao especificado",
        #    keyvalues=[("0","default"),("2017",2017),("2020",2020),("2025",2025),
        #               ("2030",2030),("2035",2035),("2040",2040)])

        pb.add_select_matrix(tool_attribute_name="mat_cg_ti", filter=["FULL"], allow_none=True, id=True,
            title='DISTRIBUICAO E DIVISAO MODAL: Matriz de Custo Generalizado de TI - entrada', note='escolha uma matriz existente, ou deixe em branco')

        pb.add_select_matrix(tool_attribute_name="mat_cg_tc", filter=["FULL"], allow_none=True, id=True,
            title='DISTRIBUICAO E DIVISAO MODAL: Matriz de Custo Generalizado de TI - entrada', note='escolha uma matriz existente, ou deixe em branco')

        #pb.add_select(tool_attribute_name="ano_dis",
        #    title="DISTRIBUICAO: Ano dos custos generalizados",note="opcional, se vazio usa o ano da projecao especificado",
        #    keyvalues=[("0","default"),("2017",2017),("2020",2020),("2025",2025),
        #               ("2030",2030),("2035",2035),("2040",2040)])

        pb.add_select(tool_attribute_name="ano_cresc_dm",
            title="DIVISAO MODAL: Ano da projecao socioeconomica",note="opcional, se vazio usa o ano da projecao especificado",
            keyvalues=[("0","default"),("2017",2017),("2020",2020),("2025",2025),
                       ("2030",2030),("2035",2035),("2040",2040)])

        pb.add_text_box(tool_attribute_name="mat_ti_resul", 
            size=4, title='Matriz TI resultante', note='Opcional, numero entre 150 e 999 - essa matriz sobrescrevera eventual matriz existente no banco', multi_line=False)

        pb.add_text_box(tool_attribute_name="mat_tc_resul", 
            size=4, title='Matriz TC resultante', note='Opcional, numero entre 150 e 999 - essa matriz sobrescrevera eventual matriz existente no banco', multi_line=False)

        pb.add_html("""
<script type="text/javascript">
    $(document).ready(function()
    {
        $("#sobrescrever_defaults").bind("change", function()
        {
            var checked = $(this).prop("checked");
            $("#mat_cg_ti")
                .closest("div.t_element").toggle(checked);
            $("#mat_cg_tc")
                .closest("div.t_element").toggle(checked);
            $("#ano_cresc_dm")
                .closest("div.t_element").toggle(checked);
            $("#mat_ti_resul")
                .closest("div.t_element").toggle(checked);
            $("#mat_tc_resul")
                .closest("div.t_element").toggle(checked);
           
        }).trigger("change");
    });
</script>""")

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.cenario_rede, self.spec_ti, self.spec_tc, self.ano_cresc, self.cenario_cresc, self.mat_cg_ti, self.mat_cg_tc, self.ano_cresc_dm, self.mat_ti_resul, self.mat_tc_resul)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Modelo executado com sucesso.")

    def __call__(self, cenario_rede, spec_ti, spec_tc, ano_cresc, cenario_cresc, mat_cg_ti, mat_cg_tc, ano_cresc_dm, mat_ti_resul, mat_tc_resul):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioATU = modeller.scenario
        my_app = _app.connect()
        data_explorer = my_app.data_explorer()

        #print(cenario_rede, spec_ti, spec_tc, ano_cresc, cenario_cresc, mat_cg_ti, mat_cg_tc, ano_cresc_dm, mat_ti_resul, mat_tc_resul)

        # Checa parametros
        if cenario_cresc not in ("Otimista","Medio","Pessimista","Pessimista2"):
            print( "Erro! Cenario de projecao nao definido.")
            sys.exit()
        if (not ano_cresc):
            print( "Erro! Ano de projecao nao definido.")
            sys.exit()
        # Se o cenario for passado como texto
        if cenario_rede and isinstance(cenario_rede,int):
            cenario_rede = str(cenario_rede)

        if isinstance(cenario_rede,str) and not emmebank.scenario(cenario_rede):
            print( "Erro! Cenario nao existe.")
            sys.exit()
        else:
            cenario_rede_obj = emmebank.scenario(cenario_rede)
        #if (not os.path.isfile(spec_ti)) and (not os.path.isfile(spec_tc)): 
        #    print( "Erro! Arquivos spec de TI e de TC nao existem.")
        #    sys.exit()

        if not ano_cresc_dm and (ano_cresc):
            ano_cresc_dm = ano_cresc
            
        if ano_cresc:
            ano_ger = ano_cresc
            ano_dis = ano_cresc

        if (mat_cg_ti):
            if unicode(mat_cg_ti).isnumeric():
                mat_cg_ti = "mf"+mat_cg_ti
                
        if (mat_cg_tc):
            if unicode(mat_cg_tc).isnumeric():
                mat_cg_tc = "mf"+mat_cg_tc
                
        if not emmebank.matrix(mat_cg_ti):
            print( "Erro! Matriz de Custos Generalizados especificada nao existe.")
            sys.exit()
                
        if (mat_cg_tc):
            if not emmebank.matrix(mat_cg_tc):
                print( "Erro! Matriz de Custos Generalizados especificada nao existe.")
                sys.exit()

        if (mat_ti_resul and not (150 <= mat_ti_resul <= 999)) or (mat_tc_resul and not (150 <= mat_tc_resul <= 999)):
            print( "Erro! Matriz resultante especificada fora da faixa permitida.")
            sys.exit()
            # Se especificou matrizes de saida, serão tratadas mais abaixo, após a criação do "matrizes_def"
            
        # -----------
        # Painel de controle
        # -----------

        # ferramentas do modeller de 3 etapas, alocacao de TI e de TC:
        str_3etapas = "TTC.TresEtapas"
        str_alocaTI = "TTC.AlocaTI"
        str_alocaTC = "TTC.AlocaTC"

        matrizes_cgTITC_le = {2017:["mf120","mf121"],2020:["mf124","mf125"],2025:["mf126","mf127"],2030:["mf128","mf129"],2035:["mf130","mf131"],2040:["mf132","mf133"]}
        matrizes_cgTITC_grava = {2017:["mf120","mf121"],2020:["mf124","mf125"],2025:["mf126","mf127"],2030:["mf128","mf129"],2035:["mf130","mf131"],2040:["mf132","mf133"]}

        if mat_cg_ti:
            matrizes_cgTITC_le[ano_cresc_dm][0]=str(mat_cg_ti)
        if mat_cg_tc:
            matrizes_cgTITC_le[ano_cresc_dm][1]=str(mat_cg_tc)

        matrizes_def = {2017:["mf122","mf123"],2020:["mf134","mf135"],2025:["mf136","mf137"],2030:["mf138","mf139"],2035:["mf140","mf141"],2040:["mf142","mf143"]}

        if mat_ti_resul:
            matrizes_def[ano_cresc_dm][0]="mf"+str(mat_ti_resul)
        if mat_tc_resul:
            matrizes_def[ano_cresc_dm][1]="mf"+str(mat_tc_resul)
       
       
        #print("Script 4 etapas", cenario_rede, spec_ti, spec_tc, ano_cresc, cenario_cresc, mat_cg_ti, mat_cg_tc, ano_cresc_dm, mat_ti_resul, mat_tc_resul)
       
        # -----------------
        tempo = time.time()
        # ==================
        print "início da execução: ", time.ctime()
        # ------------------

        # Checa se existem matrizes de CG, senão copia de 2017
        if not emmebank.matrix(matrizes_cgTITC_le[ano_cresc][0]):
            #copia CG-TI de 2017 no ano futuro
            copy_matrix = _m.Modeller().tool("inro.emme.data.matrix.copy_matrix")
            matrix_cg_2017 = emmebank.matrix(matrizes_cgTITC_le[2017][0])
            copy_matrix(from_matrix=matrix_cg_2017,
                              matrix_id=matrizes_cgTITC_le[ano_cresc][0],
                              matrix_name="CGTI_ano"+ano_cresc,
                              matrix_description="Custo Generalizado de TI ano "+ano_cresc) 

        if not emmebank.matrix(matrizes_cgTITC_le[ano_cresc][1]):
            #copia CG-TC de 2017 no ano futuro
            copy_matrix = _m.Modeller().tool("inro.emme.data.matrix.copy_matrix")
            matrix_cg_2017 = emmebank.matrix(matrizes_cgTITC_le[2017][1])
            copy_matrix(from_matrix=matrix_cg_2017,
                              matrix_id=matrizes_cgTITC_le[ano_cresc][1],
                              matrix_name="CGTC_ano"+ano_cresc,
                              matrix_description="Custo Generalizado de TC ano "+ano_cresc) 

        # Troca cenario
        data_explorer.replace_primary_scenario(cenario_rede_obj) 

        # ------------------
        # ------------------
        # ------------------
        print "Parte 1: Roda 3 etapas ",
        # ------------------
        # ------------------
        # ------------------
        tempotarefa = time.time()

            
        # Roda 3 etapas
        tres_etapas = _m.Modeller().tool(str_3etapas)
        tres_etapas(ano_cresc, cenario_cresc, matrizes_cgTITC_le[ano_cresc][0], matrizes_cgTITC_le[ano_cresc][1], ano_cresc_dm, mat_ti_resul, mat_tc_resul)

        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
        # ------------------
        # ------------------
        print "Parte 2: Aloca TI ",
        # ------------------
        # ------------------
        # ------------------
        tempotarefa = time.time()

        #Aloca TI e salva CGs
        if spec_ti:
            alocaTI = _m.Modeller().tool(str_alocaTI)
            alocaTI[3]["specification"]["classes"][0]["demand"]=matrizes_def[ano_cresc][0]
            alocaTI[3]["specification"]["classes"][0]["results"]["od_travel_times"]["shortest_paths"]=matrizes_cgTITC_grava[ano_cresc][0]
            alocaTI()

        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
        # ------------------
        # ------------------
        print "Parte 3: Aloca TC",
        # ------------------
        # ------------------
        # ------------------
        tempotarefa = time.time()

        #Aloca TC e salva CGs
        if spec_tc:
            alocaTC = _m.Modeller().tool(str_alocaTC)         
            alocaTC[5]["specification"]["demand"]=matrizes_def[ano_cresc][1]
            alocaTC[5]["specification"]["od_results"]["total_impedance"]=matrizes_cgTITC_grava[ano_cresc][1]
            alocaTC()

        print "Fim da execucao. Tempo total decorrido: ", "%0.2f" % ((time.time()-tempo)/60), "min"
        # ------------------
