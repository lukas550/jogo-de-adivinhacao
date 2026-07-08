print('\nJogo de Adivinhação\n') # Status: incompleto // TODO: n/
ranking = {

}
funcionalidades = {
    '1': 'Jogar',
    '2': 'Ver Ranking',
    '3': 'Sair',
}

def lin(char, qtd=30):
    return print(char * qtd)

def menu(principal=False, jogo=False):
    if principal == True:
        lin('-')
        for numero, função in funcionalidades.items():
            print(f'{numero}. {função}')
        lin('-')
    elif jogo == True:
        pass # adicionado em breve...


# Principal
menu(principal=True)
print()
print('Para chamar o menu novamente digite "menu"! Vá escolhendo os números das opções que deseja')
print('Boa sorte!')
print()
while True:
    escolha = input('= ').lower().strip()
    if escolha == 'menu':
        menu(principal=True)
    elif escolha == '1':
        pass
    elif escolha == '2':
        pass
    elif escolha == '3':
        print('\nEncerrando...\n')
        break
    else:
        print('\nOpção inválida!\n')