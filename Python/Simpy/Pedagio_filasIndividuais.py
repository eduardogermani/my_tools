import random as rd
import simpy as sim

#Parâmetros da simulação
lb = 0.1 # tempo médio entre checagas de clientes
mu = 0.5 # tempo médio de atendimento no servidor
nc = 2   # numero de cabines
nas = 1   # numero de atendimentos simultaneos por cabine

def tamanhoFila(R):                                                  
    """ Total number of customers in the resource R"""
    return (len(R.waitQ)+len(R.activeQ))                            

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
        env.process(atendimento(env, carro_i, servidores, chegada))
    
def atendimento(env, car_i, servidores, tchegada):
    ''' Função que ocupa o servidor e realiza o atendimento'''
    Qlength = [tamanhoFila(servidores[i]) for i in range(nc)]      


    request = servidores.request()  #solicita o recurso ao servidor  VERIFICAR AQUI
    #aguarda em fila até a liberação do recurso e o ocupa
    yield request
    inicia = env.now #tempo do início do atendimento
    print('guiche inicia atendimento do carro %d em %.1f minutos' % (car_i, env.now))
    print('Carros na fila = %i.' % len(servidores.queue))
    # aguarda um tempo de atendimento exponencialmente distribuido
    yield env.timeout(rd.expovariate(1.0/mu))
    ta = env.now - inicia
    tt = env.now - tchegada
    print('Guiche termina o atendimento do carro %d em %.1f minutos' %(car_i, env.now))
    print('O carro %d ficou %.1f minutos no atendimento e %.1f minutos no sistema' %(car_i, ta, tt))
    # libera o recurso servidor -> guiche
    yield servidores.release(request)

# Realizando as simulações
env = sim.Environment()                     #cria environment do modelo
servidores = [sim.Resource(env, capacity=nas, name="Cabine1"),sim.Resource(env, capacity=nas, name="Cabine2")]   #cria o recurso servidor (cabines de pedagio)
env.process(chegadas(env))                  #inicia o processo de geração de chegadas
env.run(until=10)                           #executa o modelo por 10 minutos

# comentários:
# Essa simulação considera fila única, independente do número de cabines. Na vidareal não é assim, ele escolhe uma fila (de menor tamanho) e fica nela, independente do tempo das demais.
