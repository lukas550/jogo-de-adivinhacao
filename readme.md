# Jogo de Adivinhação

Jogo de terminal desenvolvido em Python, onde o jogador tenta descobrir um número secreto sorteado pelo programa, dentro de um número limitado de tentativas. A quantidade de tentativas e o intervalo de números variam de acordo com a dificuldade escolhida.

## Como funciona

Ao iniciar o programa, um menu é exibido com três opções: jogar, ver estatísticas ou sair. Ao escolher jogar, o usuário seleciona uma dificuldade entre Fácil, Médio ou Difícil. Cada dificuldade define dois valores: o intervalo de números possíveis (o limite) e a quantidade de tentativas disponíveis.

O programa sorteia um número dentro desse intervalo usando o módulo `random`. A cada tentativa, o jogador digita um número e recebe uma dica dizendo se o número secreto é maior ou menor que o valor digitado. O jogo termina quando o jogador acerta o número ou quando as tentativas se esgotam.

Todas as partidas jogadas na sessão atual são registradas: número de partidas, vitórias, derrotas e o percentual de aproveitamento (vitórias divididas pelo total de partidas). Essas informações podem ser consultadas a qualquer momento pela opção de estatísticas do menu.

## Níveis de dificuldade

| Dificuldade | Intervalo de números | Tentativas disponíveis |
|-------------|----------------------|------------------------|
| Fácil       | 1 a 50               | 10                     |
| Médio       | 1 a 100              | 7                      |
| Difícil     | 1 a 200              | 5                      |

## Estrutura do código

O programa é dividido em funções, cada uma responsável por uma parte específica:

- `lin`: imprime uma linha decorativa repetindo um caractere, usada para organizar visualmente a saída no terminal.

- `menu`: exibe as opções principais do programa.

- `escolher_dificuldade`: exibe as dificuldades disponíveis e retorna o nome escolhido junto com seus dados (limite e tentativas).

- `jogar`: contém toda a lógica da partida, incluindo o sorteio do número, o loop de tentativas, a validação da entrada do usuário e a atualização das estatísticas.

O tratamento de erros com `try/except` garante que o programa não trave caso o usuário digite um valor que não seja um número válido ou que esteja fora do intervalo permitido.

## Como executar

1. Certifique-se de ter o Python 3 instalado.
2. Clone este repositório ou baixe o arquivo `jogodeadivinhacao.py`.
3. Execute o programa pelo terminal:
   ```
   python jogodeadivinhacao.py
   ```
4. Siga as instruções exibidas na tela.

## Tecnologias utilizadas

- Python 3
- Módulo `random`, da biblioteca padrão da linguagem

## Autor

Lukas — projeto desenvolvido durante os estudos de Python, aplicando os conceitos de dicionários, funções, loops, condicionais e tratamento de erros.