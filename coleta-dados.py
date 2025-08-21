import psutil
import time
import pandas as pd
import datetime

arr = []

def coletarDados():
    cpu = psutil.cpu_percent(interval=1, percpu=False)
    ram = psutil.virtual_memory()
    disco = psutil.disk_usage('/')
    tempo = time.time()
    dtHora = datetime.datetime.fromtimestamp(tempo)
    formatada = dtHora.strftime("%Y-%m-%d %H:%M:%S")
    dic = {}

    dic['CPU'] = cpu
    dic['RAM'] = ram[2]
    dic['Disco'] = disco[3]
    dic['Timestamp'] = formatada

    arr.append(dic)
    print(arr)

for i in range(50):
    coletarDados()
    time.sleep(10)

def transformarCSV():
    df = pd.DataFrame(arr) 
    df.to_csv('dados.csv', index=False, encoding='utf-8')

transformarCSV()



