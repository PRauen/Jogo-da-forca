import json, random, requests

def palavra_aleatória():
    url = 'https://api.dicionario-aberto.net/random'
    resposta = requests.get(url)
    palavra = resposta.json()
    palavra = palavra['word'].upper()
    #print(palavra)
    return palavra

#def carregar_palavras()
# with open('palavras.json', 'r', encoding='utf-8') as f:
#     palavras = json.load(f)
#        return palavras

with open('forca.json', 'r', encoding='utf-8') as f:
    forca = json.load(f)

cont = 0

while True:
    #palavra = random.choice(palavras)
    palavra = palavra_aleatória()
    progresso = ['_'] * len(palavra)
    erros = []
    chances = 6

    print(f'\nA palavra tem {len(palavra)} letras, você tem {chances} chances.')
    print(' '.join(progresso))

    while True:
        if progresso.count('_') == 0:
            cont += 1
            print(f'Parabéns, você venceu!\n')
            break

        chute = input('\nEscolha uma letra para jogar: ').strip().upper()

        if not chute:
            print(f'Essa não é uma letra válida.')
            continue
        elif chute.isnumeric():
            print(f'Essa não é uma letra válida.')
            continue
        elif not chute.isalpha():
            print(f'Essa não é uma letra válida.')
            continue

        if chute in palavra:
            print(f'Boa! Temos a letra "{chute}".')
            if chute in erros:
                print(f'Você já usou as letras: {erros}')

            for i, l in enumerate(palavra):
                if chute == l:
                    progresso[i] = chute
            print(' '.join(progresso))
            continue
        else:
            if chances > 1:
                print(f'\nQue pena, não temos a letra "{chute}".')
                erros.append(chute)
                estágio = len(erros)
                print('\033[031m' + forca[estágio] + '\033[0m')
                chances -= 1
                print(f'Agora você só tem \033[034m{chances}\033[0m chances.')
                print(f'Você já usou as letras: \033[033m{erros}\033[0m')
                print(' '.join(progresso))
            else:
                print('\033[031m' + forca[-1] + '\033[0m')
                print('Que pena, você perdeu!')
                print(f'A palavra sorteada foi: {palavra}.\n')
                break

    while True:
        try:
            opção = input('Quer continuar? [S/N] ').strip().upper()
            if opção not in 'SN':
                print('Opção inválida')
        except ValueError:
            print('Opção inválida!')
        if opção == 'N':
            print(f'Você venceu {cont} partidas.')
            print('Finalizando...')
            quit()
        elif opção == 'S':
            break



