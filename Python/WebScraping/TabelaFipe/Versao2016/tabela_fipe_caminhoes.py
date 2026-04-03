#!/usr/bin/env python3

import json
import sys
import urllib.request


def marcas():
    url_marcas = 'http://fipeapi.appspot.com/api/1/caminhoes/marcas.json'
    opener = urllib.request.build_opener()

    with opener.open(url_marcas) as fd:
        content = fd.read().decode()

    return json.loads(content)

def veiculos(marca_id):
    url_veiculos = 'http://fipeapi.appspot.com/api/1/caminhoes/veiculos/'+str(marca_id)+'.json'
    opener = urllib.request.build_opener()

    with opener.open(url_veiculos) as fd:
        content = fd.read().decode()

    return json.loads(content)
    
def veiculo(marca_id, veiculos_id):
    url_veiculo = 'http://fipeapi.appspot.com/api/1/caminhoes/veiculo/'+str(marca_id)+'/'+str(veiculos_id)+'.json'
    opener = urllib.request.build_opener()

    with opener.open(url_veiculo) as fd:
        content = fd.read().decode()

    return json.loads(content)

def veiculo_ano(marca_id, veiculos_id, veiculo_id):
    url_veiculoano = 'http://fipeapi.appspot.com/api/1/caminhoes/veiculo/'+str(marca_id)+'/'+str(veiculos_id)+'/'+str(veiculo_id)+'.json'
    opener = urllib.request.build_opener()

    with opener.open(url_veiculoano) as fd:
        content = fd.read().decode()

    return json.loads(content)


if __name__ == '__main__':
    
    arq_sai = open("tabela_fipe_caminhoes.txt","w")
    arq_sai.write("fipe_codigo;referencia;name;preco;time;key;id;marca;combustivel;ano_modelo;veiculo\n")

    v_marcas = marcas()
    #print(dic_marcas)
    for d_marca in v_marcas:
        #print(d_marca['key'],d_marca['id'])
        v_veiculos = veiculos(d_marca['id'])
        for d_veiculos in v_veiculos:
            #print(d_veiculos['key'],d_veiculos['id'])
            v_veiculo = veiculo(d_marca['id'],d_veiculos['id'])
            for d_veiculo in v_veiculo:
                v_veiculoano = veiculo_ano(d_marca['id'],d_veiculos['id'],d_veiculo['id'])
                for chave,valor in v_veiculoano.items():
                    arq_sai.write(str(valor)+";") 

                arq_sai.write("\n")

