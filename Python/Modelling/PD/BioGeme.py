import pandas as pd
import biogeme.biogeme as bio
import biogeme.database as db
from biogeme import models
from biogeme.expressions import Beta, Variable, PanelLikelihoodTrajectory, log # <- Correção da importação

# 1. CARREGAMENTO DOS DADOS (FORMATO WIDE)
try:
    df_wide = pd.read_csv(r'C:\Users\egerm\OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA\Área de Trabalho\Teste-PD\Dados_AutosBaixaRenda.csv', sep=';')
except FileNotFoundError:
    # Criação de um mock idêntico à sua estrutura para que você teste o script imediatamente
    dados_ficticios = {'ID_VIAJANTE': [1, 2]}
    for i in range(1, 7):
        dados_ficticios[f'Custo{i}'] = [7.0, 14.0]
        dados_ficticios[f'Tempo{i}'] = [15.0, 30.0]
        dados_ficticios[f'Escolha{i}'] = [1, 2] # 1 para A (Pedágio), 2 para B (Não Pedagiado)
    df_wide = pd.DataFrame(dados_ficticios)

# 2. REESTRUTURAÇÃO DE WIDE PARA LONG
lista_cenarios = []
for i in range(1, 7):
    cenario = df_wide[['ID_VIAJANTE', f'Custo{i}', f'Tempo{i}', f'Escolha{i}']].copy()
    cenario.columns = ['ID_VIAJANTE', 'CUST_ped', 'TIM_nped', 'CHOICE']
    cenario['CENARIO_ID'] = i
    lista_cenarios.append(cenario)

df_long = pd.concat(lista_cenarios, ignore_index=True)
df_long = df_long.sort_values(by=['ID_VIAJANTE', 'CENARIO_ID']).reset_index(drop=True)

# Inicializa o banco de dados e define a coluna de agrupamento do painel
database = db.Database('dados_pedagio_painel', df_long)
database.panel('ID_VIAJANTE')

# 3. DEFINIÇÃO OPERACIONAL DAS VARIÁVEIS DO BANCO
CHOICE = Variable('CHOICE')
CUST_ped = Variable('CUST_ped')
TIM_nped = Variable('TIM_nped')

# 4. PARÂMETROS A SEREM ESTIMADOS (BETAS)
ALFA0 = Beta('ALFA0', 0, None, None, 0)      # Constante da Rota Pedagiada
BETA0 = Beta('BETA0', 0, None, None, 0)      # Sensibilidade ao Custo
GAMA0 = Beta('GAMA0', 0, None, None, 0)      # Sensibilidade ao Tempo

# 5. FUNÇÕES DE UTILIDADE BINÁRIA
V_ped = ALFA0 + BETA0 * CUST_ped             # Rota A (Pedagiada)
V_nped = GAMA0 * TIM_nped                    # Rota B (Não Pedagiada - Referência sem constante)

V = {1: V_ped, 2: V_nped}
av = {1: 1, 2: 1}                            # Ambas sempre disponíveis

# 6. FORMULAÇÃO DA VEROSSIMILHANÇA EM PAINEL
# Calcula a probabilidade multinomial/binomial do modelo logit para cada linha
obsprob = models.logit(V, av, CHOICE)

# PanelLikelihoodTrajectory faz a produtória interna das escolhas agregadas pelo 'ID_VIAJANTE'
condprobpanel = PanelLikelihoodTrajectory(obsprob) # <- Substituição correta do bio.Product

# Aplicação do logaritmo para cálculo da Log-Likelihood
logprob = log(condprobpanel)

# 7. EXECUÇÃO DO BIOGEME
biogeme_object = bio.BIOGEME(database, logprob)
biogeme_object.modelName = 'modelo_logit_binomial_painel'

# Configurações de execução
biogeme_object.generateHtml = True
biogeme_object.generatePickle = False
resultados = biogeme_object.estimate()

# 8. EXIBIÇÃO DO RELATÓRIO
print("\n================ PARAMETROS ESTIMADOS ================")
#print(resultados.getEstimatedParameters()[['Value', 'Std Error', 't-test', 'p-value']])
print(resultados.getEstimatedParameters())

# Cálculo de Disposição a Pagar / Valor do Tempo (VOT) por hora
coeficientes = resultados.get_beta_values()
vot = (coeficientes['GAMA0'] / coeficientes['BETA0']) * 60
print(f"\nValor do Tempo Estimado (VOT): R$ {vot:.2f} / hora")