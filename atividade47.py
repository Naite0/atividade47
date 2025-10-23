# Contagem Regressiva para Inicialização do Sistema
# Use for para exibir uma contagem regressiva de 10 até 0 e, 
# ao final, mostre “Sistema inicializado com sucesso!”

import time

contagem = 11

for i in range(11):
    contagem -= 1
    print(contagem)
    time.sleep(1)
    if contagem == 0:
        print("Sistema inicializado com sucesso.")