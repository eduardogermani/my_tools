with open( r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_02_ET_CONCER\LEV_DADOS\DADOS PESQUISA QUEDA DE VEICULOS EM 2016\RAIS\CAGED\tudo.csv", "r" ) as f:
    with open( r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_02_ET_CONCER\LEV_DADOS\DADOS PESQUISA QUEDA DE VEICULOS EM 2016\RAIS\CAGED\tudo2.csv", "w" ) as f2:
        for line in f:
            f2.write(line.replace("{ñ c", "0").replace("{ñ", "0"))
