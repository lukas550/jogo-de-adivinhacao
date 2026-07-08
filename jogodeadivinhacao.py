print('\nJogo de Adivinhação\n') # Status: incompleto // TODO: n/
import random
ranking = {

}
funcionalidades = {
    '1': 'Jogar',
    '2': 'Ver Ranking',
    '3': 'Sair',
}
dificuldades = {
    'Fácil': {'tentativas': 10, 'limite': 50},
    'Médio': {'tentativas': 7, 'limite': 100},
    'Difícil': {'tentativas': 5, 'limite': 200}
}

def lin(char, qtd=30):
    return print(char * qtd)

def menu():
    lin('-')
    for numero, função in funcionalidades.items():
        print(f'{numero}. {função}')
    lin('-')

def escolher_dificuldade():
    for i, dificuldade in enumerate(dificuldades, 1):
        print(f'{i}. {dificuldade}')
    while True:
        escolha = input('Escolha o número da dificuldade: ').strip()
        if escolha == '1':
            print('Escolhido: Fácil!')
            return dificuldades['Fácil']
        elif escolha == '2':
            print('Escolhido: Médio!')
            return dificuldades['Médio']
        elif escolha == '3':
            print('Escolhido: Difícil!')
            return dificuldades['Difícil']
        else:
            print('\nEscolha algo válido!\n')


# Principal
menu()
print()
print('Para chamar o menu novamente digite "menu"! Vá escolhendo os números das opções que deseja')
print('Boa sorte!')
print()
while True:
    escolha = input('= ').lower().strip()
    if escolha == 'menu':
        menu()
    elif escolha == '1':
        nivel = escolher_dificuldade()
        limite = nivel['limite']
        tentativas = nivel['tentativas']
        print()
    elif escolha == '2':
        pass
    elif escolha == '3':
        print('\nEncerrando...\n')
        break
    else:
        print('\nOpção inválida!\n')