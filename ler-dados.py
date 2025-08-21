import pandas as pd
import datetime 
import time

dados = pd.read_csv('dados.csv')

print(r"""
 ____                         _           _                          
| __ )  ___ _ __ ___   __   _(_)_ __   __| | ___     __ _  ___       
|  _ \ / _ \ '_ ` _ \  \ \ / / | '_ \ / _` |/ _ \   / _` |/ _ \      
| |_) |  __/ | | | | |  \ V /| | | | | (_| | (_) | | (_| | (_) |     
|____/ \___|_| |_| |_|   \_/ |_|_| |_|\__,_|\___/   \__,_|\___/      
 _      _ _                   _            _           _           _ 
| | ___(_) |_ ___  _ __    __| | ___    __| | __ _  __| | ___  ___| |
| |/ _ \ | __/ _ \| '__|  / _` |/ _ \  / _` |/ _` |/ _` |/ _ \/ __| |
| |  __/ | || (_) | |    | (_| |  __/ | (_| | (_| | (_| | (_) \__ \_|
|_|\___|_|\__\___/|_|     \__,_|\___|  \__,_|\__,_|\__,_|\___/|___(_)  
""")

def exibirDigitado(numdig):
    if numdig == 1:
        print(f'Você escolheu 1\nExibir o uso médio de RAM da última hora')
        dados['Timestamp'] = pd.to_datetime(dados['Timestamp'])
        finalPeriodo = dados['Timestamp'].max()
        comecoPeriodo = finalPeriodo - pd.Timedelta(hours=1)

        dadosUmaHora = dados[(dados['Timestamp'] >= comecoPeriodo) & (dados['Timestamp'] < finalPeriodo)]

        print(f'Exibindo resultado: {dadosUmaHora['RAM'].mean():.2f}')

    elif numdig == 2:
        print(f'Você escolheu 2\nExibir o pico de uso de CPU em determinado período')
        dados['Timestamp'] = pd.to_datetime(dados['Timestamp'])

        horarioInicial = input("Digite neste formato(2025-08-18 21:26:25) o horário inicial: ")
        horarioFinal = input("Digite neste formato(2025-08-18 21:26:25) o horário final: ")

        horarioInicial = pd.to_datetime(horarioInicial)
        horarioFinal = pd.to_datetime(horarioFinal)

        dadosUmaHora = dados[(dados['Timestamp'] >= horarioInicial) & (dados['Timestamp'] < horarioFinal)]

        print(f'Exibindo resultado: {dados['CPU'].max():.2f}')

    else:
        print(f'Você escolheu 3\nExibir a média de uso de disco nos últimos N minutos')
        min = int(input('Inserir a quantidade de minutos: '))
        print(f'Exibindo resultado: {dados['Disco'].tail(min*7).mean():.2f}')

while(True):
    print('Digite seu valor: ')
    print('1 - Exibir o uso médio de RAM da última hora')
    print('2 - Exibir o pico de uso de CPU em determinado período')
    print('3 - Exibir a média de uso de disco nos últimos N minutos')
    numdig = int(input())

    if numdig == 1 or numdig == 2 or numdig == 3:
        exibirDigitado(numdig)
        break

    else:
        print('Valor inválido')
        continue    

