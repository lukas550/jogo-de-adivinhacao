print('\nJogo de Adivinhação\n') # Status: Completo
import random
funcionalidades = {
    '1': 'Jogar',
    '2': 'Estatísticas',
    '3': 'Sair',
}
estatisticas = {
    'partidas': 0,
    'vitorias': 0,
    'derrotas': 0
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
            return 'Fácil', dificuldades['Fácil']
        elif escolha == '2':
            print('Escolhido: Médio!')
            return 'Médio', dificuldades['Médio']
        elif escolha == '3':
            print('Escolhido: Difícil!')
            return 'Difícil', dificuldades['Difícil']
        else:
            print('\nEscolha algo válido!\n')

def jogar(limite, tentativas, nivel):
    tentativas_total = tentativas
    estatisticas['partidas'] += 1
    nu_secreto = random.randint(1, limite)
    print(f'Bem vindo ao jogo de adivinhação! Você escolheu a dificuldade {nivel}, então terá {tentativas} tentativas e')
    print(f'precisa encontrar um número de 1 até {limite}, boa sorte!')
    lin('*')
    while tentativas != 0:
        try:
            print(f'\nTentativas: {tentativas}\n')
            nu_escolhido = int(input('= '))
            print()
            if nu_escolhido <= 0 or nu_escolhido > limite:
                raise ValueError
        except ValueError:
            print('Digite um valor válido!')
        else:
            if nu_escolhido != nu_secreto:
                tentativas -= 1
                print('Você não acertou mas...')
                print()
                if nu_escolhido > nu_secreto:
                    print('Seu número escolhido é maior que o número secreto!')
                elif nu_escolhido < nu_secreto:
                    print('Seu número escolhido é menor que o número secreto!')
                else:
                    print('Fusca capotado!')
            else:
                estatisticas['vitorias'] += 1
                print('PARABÉNS!! VOCÊ ACERTOU!! :DD')
                print(f'Você acertou em {tentativas_total - tentativas} tentativas!')
                break
    else:
        estatisticas['derrotas'] += 1
        print(f'Você perdeu! O número secreto era {nu_secreto}')
    lin('*')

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
        lin('-')
        nivel_nome, nivel = escolher_dificuldade()
        limite = nivel['limite']
        tentativas = nivel['tentativas']
        lin('-')
        print()
        lin('-')
        jogar(limite, tentativas, nivel_nome)
        lin('-')
    
    elif escolha == '2':

        lin('*')
        for estatistica, valor in estatisticas.items():
            print(f'{estatistica.capitalize()}: {valor}')
        if estatisticas['partidas'] > 0:
            print(f'Aproveitamento: {estatisticas["vitorias"] / estatisticas["partidas"] * 100:.1f}%')
        else:
            print('Aproveitamento: 0%')
        lin('*')

    elif escolha == '3':

        print('\nEncerrando...\n')
        break

    else:
        print('\nOpção inválida!\n')