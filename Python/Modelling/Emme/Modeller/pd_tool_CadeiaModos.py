#!/usr/bin/python2.7
# -*- coding: cp1252 -*-

# Script para Ler o arquivo de saida do Path Details e analisa-lo, gerando arquivo de saída com as cadeias de modos e #passageiros
#
# Este script deve ser utilizado como uma ferramenta do Modeller dentro do aplicativo Emme
# by Eduardo Germani

import inro.modeller as _m
import shlex

class PdAnalysis(_m.Tool()):
    arqpd  = _m.Attribute(str)
    arqsai = _m.Attribute(str)
    tool_run_msg = ""

    def page(self):      # define a interface grafica
        pb = _m.ToolPageBuilder(self)
        pb.title="Analisa Path Details"

        pb.add_select_file(tool_attribute_name="arqpd", 
            window_type="file", 
            file_filter="*",
            start_path="C:/",
            title='Arquivo do Path Details',
            note='Arquivo texto')

        pb.add_select_file(tool_attribute_name="arqsai", 
            window_type="save_file", 
            file_filter="*",
            start_path="c:/",
            title='Arquivo de saida das analises',
            note='Arquivo texto')

        return pb.render()

    def run(self):    # executa qdo o botao Run e pressionado
        self.tool_run_msg = "Rodando ferramenta"
        self(self.arqpd, self.arqsai)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Ferramenta rodada com sucesso.")
    @_m.logbook_trace(name="Ferramenta customizada", save_arguments=True)

    def __call__(self,arqpd,arqsai):    # e' chamado por um script ou outra tool
        modeller = _m.Modeller()
        emmebank = modeller.emmebank

        c1ok, c2ok, c3ok = False, False, False
        with open(arqpd) as f:
            vchain = {}  # dicionario para guardar resultados no formato: cadeia:[demanda]
            vestac = {}  # dicionario para guardar resultados no formato: estacao:[demanda]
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
                    for trip in mSubPath:
                        if trip[1] == "-":
                            # schain += trip[cpspat.index("mode")]
                            pass
                        else:
                            schain += trip[cpsptr.index("mode")]
                    while schain.lower().count('mm') > 0:    # troca mm por m (nao tem mm na OD)
                        schain = schain.lower().replace('mm','m')
                    while schain.lower().count('rr') > 0:    # troca rr por r (nao tem rr na OD)
                        schain = schain.lower().replace('rr','r')
                    schain = schain.replace("w","o")   # descarta as areas dos onibus de outros municipios e trata como somente "o"
                    schain = schain.replace("x","o")
                    schain = schain.replace("y","o")
                    schain = schain.replace("z","o")
                    volume_float = float(mOD[cpviagem.index("vol")].replace(',','.'))
                    if schain in vchain:   # adiciona o volume na lista de cadeias diferentes
                        vchain[schain] += volume_float  # 1 para numero de caosos
                    else:
                        vchain[schain] = volume_float  # 1 para numero de caosos

        # Grava arquivo de saida com cadeias de modos
        with open(arqsai, 'w') as f:
            for item in vchain:
                f.write("{cadeia};{valor}\n".format(cadeia = item, valor = vchain[item]))
