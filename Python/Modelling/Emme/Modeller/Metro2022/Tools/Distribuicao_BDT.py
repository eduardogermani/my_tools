#!/usr/bin/python2.5

import inro.modeller as _m
import traceback as _traceback

class CalibraBeta(_m.Tool()):

    def page(self):
        pb = _m.ToolPageBuilder(self, title="Calibra Beta",
                     description="Calibra o parametro Beta do modelo de distribuicao",
                     branding_text="Rede da RMSP")
        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        try:
            self()
            self.tool_run_msg = _m.PageBuilder.format_info(
            "Programa terminado com sucesso")
        except Exception, e:
            self.tool_run_msg += _m.PageBuilder.format_exception(
                e, _traceback.format_exc(e))
            raise

    @_m.logbook_trace(name="CalibraBeta", save_arguments=True)


    def __call__(self):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioAtu = modeller.scenario
        #=====================
        # Matrizes de Insumos:
        #=====================
        # MF: CG de TI
        mfcgTI_id='mf92'
        # MF: CG de TC
        mfcgTC_id='mf100'
        # MF: Demanda total observada
        #mfdemObsTI_id='mf51'
        # MO: Vetor de Origens do modelo de Geracao 
        modemGer_id='mo25'
        # MD: Vetor de Destinos do modelo de Geracao 
        mddemGer_id='md25'
        # Beta: valor da contante da eq gravitacional
        beta=0.0310
        #=====================
        # Matrizes temporarias:
        #=====================
        # Custo Generalizado Total
        mfcgTOT_id = 'mf16'
        # Totais de destino (geracao) balanceado
        mddemGerBal_id = 'md10'
        # Matriz de fatores
        mffatores_id = 'mf18'
        #=====================
        # Matrizes resultantes:
        #=====================
        mfDemMod_id = 'mf110'

        #Instancia objetos das matrizes de insumos
        mfcgTI = emmebank.matrix(mfcgTI_id)
        mfcgTC = emmebank.matrix(mfcgTC_id)
        #mfdemObsTI = emmebank.matrix(mfdemObsTI_id)
        modemGer = emmebank.matrix(modemGer_id)
        mddemGer = emmebank.matrix(mddemGer_id)
        mddemGerBal = emmebank.matrix(mddemGerBal_id)
        #Instancia objetos dos dados das matrizes de insumos
        #mfcgTI_data = mfcgTI.get_data()
        #mfcgTC_data = mfcgTC.get_data()
        #mfdemObsTI_data = mfdemObsTI.get_data()
        modemGer_data = modemGer.get_data()
        mddemGer_data = mddemGer.get_data()

        #Cria a matriz de custo generalizado medio
        create_matrix = _m.Modeller().tool("inro.emme.data.matrix.create_matrix")
        mfcgTOT = create_matrix(matrix_id=mfcgTOT_id, matrix_name="mfcgTOT", matrix_description="CG_Medio", default_value=0, overwrite=True) 

        #Cria a matriz de destinos balanceada
        mddemGerBal = create_matrix(matrix_id=mddemGerBal_id, matrix_name="mdtemp", matrix_description="md temporaria", default_value=0, overwrite=True) 

        print("Calcula a matriz de custo generalizado medio dos transportes individual e coletivo")
        calcula_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_calculator")
        specification = {"type": "MATRIX_CALCULATION", "result": mfcgTOT_id, "expression": "("+mfcgTI_id+"*1+"+mfcgTC_id+"*1)/2", "constraint": {"by_zone": None, "by_value": None}}
        report = calcula_matrix(specification) 
        mfcgTOT_data = mfcgTOT.get_data()

        #Cria a matriz de fatores
        mffatores = create_matrix(matrix_id=mffatores_id, matrix_name="mffat", matrix_description="Matriz de fatores", default_value=0, overwrite=True)

        #Prepara Fratar
        balance_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_balancing")
        balance_matrix_spec = {
                "type": "MATRIX_BALANCING",
                "od_values_to_balance": "mfxx",
                "origin_totals": "moxx",
                "destination_totals": "mdxx",
                "third_dimension": None,
                "constraint": {
                    "by_zone": {
                        "origins": "1,999999",
                        "destinations": "1,999999"
                    },
                    "by_value": None
                },
                "results": {
                    "od_balanced_values": "mf126",
                    "origin_coefficients": None,
                    "destination_coefficients": None
                },
                "max_iterations": 200,
                "max_relative_error": 0.0001
            }


        # INICIO
        #mfDemMod_data = mfdemObsTI_data

        #-------------
        print("Matriz de Fatores")
        #Calcula a matriz de custo generalizado medio dos transportes individual e coletivo
        specification = {"type": "MATRIX_CALCULATION", "result": mffatores_id, "expression": "exp(-1*"+str(beta)+"*"+mfcgTOT_id+")*(p.ne.q)", "constraint": {"by_zone": None, "by_value": None}}
        report = calcula_matrix(specification) 

        #------------------
        print("Matriz resultante de demanda")
        #Cria a matriz resultante
        mfDemMod = create_matrix(matrix_id=mfDemMod_id, matrix_name="mfDemMod", matrix_description="Matriz de resultados distrib", default_value=0, overwrite=True)
        #Prepara para Fratar
        balance_matrix_spec["od_values_to_balance"] = mffatores_id
        balance_matrix_spec["origin_totals"] = modemGer_id
        balance_matrix_spec["destination_totals"] = mddemGer_id
        balance_matrix_spec["results"]["od_balanced_values"] = mfDemMod_id
        # Corrige totais que nao batem
        matorgtot, matdsttot = 0,0
        for zonanum in modemGer_data.indices[0]:
            matorgtot += modemGer_data.get(zonanum)
        for zonanum in mddemGer_data.indices[0]:
            matdsttot += mddemGer_data.get(zonanum)
        if  abs((matorgtot/matdsttot)-1) > balance_matrix_spec["max_relative_error"]:
            for zonanum in mddemGer_data.indices[0]:
                resul = mddemGer_data.get(zonanum)*(matorgtot/matdsttot)
                mddemGer_data.set(zonanum, resul)
            mddemGerBal.set_data(mddemGer_data)
            balance_matrix_spec["destination_totals"] = mddemGerBal_id
        print("realiza balanceamento")
        report = balance_matrix(specification=balance_matrix_spec, scenario=scenarioAtu)
        print("resultados do fratar: relative_difference = " ,report['totals']['relative_difference'], " Relative_errors= ", report['relative_errors'])
        #mfDemMod_data = mfDemMod.get_data()


        print "Programa finalizado."

