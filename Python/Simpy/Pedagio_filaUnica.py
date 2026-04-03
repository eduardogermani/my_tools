import random as rd
import simpy as sim

#Parâmetros da simulação
lb = 0.1 # tempo médio entre checagas de clientes
mu = 0.5 # tempo médio de atendimento no servidor
nc = 6   # numero de cabines

def chegadas(env):
    '''Função que cria chegadas de entidades no sistema'''
    carro_i = 0
    while True:
        #intervalo de tempo entre chegadas exponencialmente distribuido
        yield env.timeout(rd.expovariate(1.0/lb))
        carro_i += 1
        chegada = env.now
        print('Carro %d chega em %.1f minutos' % (carro_i, env.now))
        # inicia o processo de atendimento
        env.process(atendimento(env, carro_i, servidor, chegada))
    
def atendimento(env, car_i, servidor, tchegada):
    ''' Função que ocupa o servidor e realiza o atendimento'''
    request = servidor.request()  #solicita o recurso ao servidor
    #aguarda em fila até a liberação do recurso e o ocupa
    yield request
    inicia = env.now #tempo do início do atendimento
    print('guiche inicia atendimento do carro %d em %.1f minutos' % (car_i, env.now))
    print('Carros na fila = %i.' % len(servidor.queue))
    # aguarda um tempo de atendimento exponencialmente distribuido
    yield env.timeout(rd.expovariate(1.0/mu))
    ta = env.now - inicia
    tt = env.now - tchegada
    print('Guiche termina o atendimento do carro %d em %.1f minutos' %(car_i, env.now))
    print('O carro %d ficou %.1f minutos no atendimento e %.1f minutos no sistema' %(car_i, ta, tt))
    # libera o recurso servidor -> guiche
    yield servidor.release(request)

# Realizando as simulações
env = sim.Environment()                     #cria environment do modelo
servidor = sim.Resource(env, capacity=nc)   #cria o recurso servidor (cabines de pedagio)
env.process(chegadas(env))                  #inicia o processo de geração de chegadas
env.run(until=10)                           #executa o modelo por 10 minutos

# comentários:
# Essa simulação considera fila única, independente do número de cabines. Na vidareal não é assim, ele escolhe uma fila (de menor tamanho) e fica nela, independente do tempo das demais.
