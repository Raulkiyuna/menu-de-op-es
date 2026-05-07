# Biblioteca para limpar a tela do terminal:
import os

# Função número 1: Calcular a soma dos números da lista e verificar se o resultado é ímpar ou par.
def calcular_impar_ou_par():
    impar_ou_par = []
    os.system('cls')
    numeros_adicionados = int(input('Digite o número que quer adicionar: '))
    impar_ou_par.append(numeros_adicionados)
    imprimir_lista(impar_ou_par)

    segundo_numero = int(input('Adicione mais um número para a soma: '))
    impar_ou_par.append(segundo_numero)
    imprimir_lista(impar_ou_par)

    adicionar_numeros_lista = input('Deseja adicionar mais números? (s/n): ')

    while adicionar_numeros_lista == 's':
        numeros_adicionados = input('\nDigite o número que quer adicionar: ')
        while True:
            try: numeros_adicionados = int(numeros_adicionados)
            except ValueError:
                print('Valor inválido, por favor digite um número.')
                numeros_adicionados = input('Digite o número que quer adicionar: ')
            else: break

        impar_ou_par.append(numeros_adicionados)
        imprimir_lista(impar_ou_par)
        adicionar_numeros_lista = input('Deseja adicionar mais números (s/n): ')

    soma_lista = sum(impar_ou_par)
    resultado = soma_lista

    if resultado % 2 == 0:
        os.system('cls')
        imprimir_lista(impar_ou_par)
        print(f'O resultado da soma deu em um número par: {resultado}')
        menu_principal()
    else:
        os.system('cls')
        imprimir_lista(impar_ou_par)
        print(f'O resultado da soma deu um número ímpar: {resultado}')
        menu_principal()

# Função que imprime os elementos de uma lista
def imprimir_lista(lista):
    os.system('cls')
    print('Lista de itens abaixo:')
    for elemento in lista:
        print(elemento)

# Função número 2: Exibir um cardápio de opções para o usuário escolher e calcular o valor total da conta com base nas escolhas feitas.
def cardapio():
    os.system('cls')
    itens_escolhidos = []
    valor_total = []
    
    # Preços e nomes dos itens do cardápio
    precos = {1: 30, 2: 18, 3: 10, 4: 50, 5: 5}
    nomes = {1: 'Hambúrguer', 2: 'Batata Frita', 3: 'Refrigerante', 4: 'Combo Completo', 5: 'Sorvete' }

    while True:
        print('--- Cardápio ---')
        print('1. Hambúrguer: R$30,00')
        print('2. Batata Frita: R$18,00')
        print('3. Refrigerante: R$10,00')
        print('4. Combo Completo: R$50,00')
        print('5. Sorvete: R$5,00')
        print('6. Exibir Itens do Pedido')
        print('0. Finalizar Pedido\n')

        opcao = input('Digite o número do item ou 0 para encerrar: ')

        while True:
            try: opcao = int(opcao)
            except ValueError:
                print('Valor inválido, por favor digite um número correspondente ao item do cardápio ou 0 para encerrar.')
                opcao = input('Digite o número do item ou 0 para encerrar: ')
            else: break

        if opcao == 0:
            break
        elif opcao in [1, 2, 3, 4, 5]:
            os.system('cls')
            itens_escolhidos.append(nomes[opcao])
            valor_total.append(precos[opcao])
            print(f'Item "{nomes[opcao]}" adicionado ao pedido. Valor: R${precos[opcao]},00')
        elif opcao == 6:
            os.system('cls')
            imprimir_lista(itens_escolhidos)
            print(f'Valor total até agora: R${sum(valor_total)},00\n')
        else:
            print('Opção inválida!')
            input('Pressione Enter para continuar...')

    total = sum(valor_total)
    
    if itens_escolhidos:
        os.system('cls')
        print(f'\nItens pedidos: {", ".join(itens_escolhidos)}')
        print(f'Total da conta: R${total},00')
    else:
        print("\nNenhum item foi escolhido.")

    menu_principal()

# Função número 3: Calcular a taxa de entrega com base na distância e se está chovendo ou não.
def calcular_taxa():
    os.system('cls')
    taxa_fixa = 5
    taxa_km = 1.5
    taxa_chuva = 5

    distancia = input('Qual a distência da entrega?: ')

    while True:
        try: distancia = float(distancia)
        except ValueError:
            print('Valor inválido, por favor digite um número para a distância.')
            distancia = input('Qual a distância da entrega?: ')
        else: break

    chuva = input('Está chovendo? (s/n): ')

    while chuva != 's' and chuva != 'n':
        print('Opção inválida, por favor escolha "s" para sim ou "n" para não.')
        chuva = input('Está chovendo? (s/n): ')

    valor_chuva = taxa_fixa + (distancia * taxa_km) + taxa_chuva
    valor_sem_chuva = taxa_fixa + (distancia * taxa_km)

    if chuva == 'n':
        print(f'A taxa de entrega é de R${valor_sem_chuva:.2f}'.replace('.', ','))
    else:
        print(f'A taxa de entrega é de R${valor_chuva:.2f}'.replace('.', ','))

    menu_principal()

# Função número 4: Calcular a multa de trânsito com base na velocidade medida e na velocidade máxima permitida.
def calcular_multa():
    os.system('cls')
    v_maxima = 50 
    limite1 = v_maxima 
    limite2 = v_maxima * 1.2 
    limite3 = v_maxima * 1.5 

    print("Velociade máxima permitida: 50 km/h")
    v_medida = input("Qual foi a velociade medida? ")

    while True:
        try: v_medida = int(v_medida)
        except ValueError:
            print('Valor inválido, por favor digite um número para a velocidade medida.')
            v_medida = input("Qual foi a velocidade medida? ")
        else: break

    if v_medida > limite1 and v_medida <= limite2 : 
        print("Você levou uma multa de R$ 130,16 e 4 pontos na CNH") 
    elif v_medida > limite2 and v_medida <= limite3: 
        print("Você levou uma multa de R$ 195,23 e 5 pontos na CNH") 
    elif v_medida > limite3: 
        print("Você levou uma multa de R$ 880,41 e Suspensão da CNH") 
    else:  
        print("Você não levou multa!") 

    menu_principal()

#Função que exibe o formulário de configuração do módulo automático para o usuário preencher suas preferências para a câmera:
def exibir_formulario():
    os.system('cls')

    print('Preencha o formulário de configuração do módulo automático para iniciar a câmera automaticamente com os ajustes pré-definidos de acordo com o ambiente que for reconhecido.')
    input('Pressione Enter para continuar...')

    os.system('cls')
    cores = input('Deseja suas fotos com as cores mais vibrantes? (s/n): ')
    while cores != 's' and cores != 'n':
        print('\nOpção inválida, por favor escolha "s" para sim ou "n" para não.')
        cores = input('Deseja suas fotos com as cores mais vibrantes? (s/n): ')

    if cores == 's':
        print('Configurações de cores vibrantes ativadas.')
    else:
        print('Configurações de cores vibrantes desativadas.')

    os.system('cls')
    luz = input('Costuma tirar fotos em ambientes com pouca luz? (s/n): ')
    while luz != 's' and luz != 'n':
        print('\nOpção inválida, por favor escolha "s" para sim ou "n" para não.')
        luz = input('Costuma tirar fotos em ambientes com pouca luz? (s/n): ')

    if luz == 's':
        print('Configuração de luminosidade em ambientes com pouca luz ativada.')
    else:
        print('Configuração de luminosidade em ambientes com pouca luz desativada.')

    os.system('cls')
    fotos_noturnas = input('Costuma tirar fotos à noite? (s/n): ')
    while fotos_noturnas != 's' and fotos_noturnas != 'n':
        print('\nOpção inválida, por favor escolha "s" para sim ou "n" para não.')
        fotos_noturnas = input('Costuma tirar fotos à noite? (s/n): ')

    if fotos_noturnas == 's':
        print('Configurações de fotos noturnas ativadas.')
    else:
        print('Configurações de fotos noturnas desativadas.')

    os.system('cls')
    estrela_lua = input('Costuma tirar fotos a noite do céu com estrelas da lua? (s/n): ')
    while estrela_lua != 's' and estrela_lua != 'n':  
        print('\nOpção inválida, por favor escolha "s" para sim ou "n" para não.')
        estrela_lua = input('Costuma tirar fotos a noite do céu com estrelas da lua? (s/n): ')

    if estrela_lua == 's':
        print('Configurações de fotos: Céu estralado salva!')
    else:
        print('Configurações de fotos: Céu estralado desativada.')

# Função número 5: Simulação do módulo automático da câmera (JOVI) que ajusta as configurações da câmera automaticamente de acordo com o ambiente reconhecido e com o prenchimento do formulário inicial para saber as prefêrencias que o usuário deseja para a câmera.
def modulo_automatico_inicial():
    os.system('cls')
    print('Módulo automático ativado, iniciando o programa...')
    input('Pressione Enter para continuar...')

    exibir_formulario()

    os.system('cls')
    print('Configurações do módulo automático salvas com sucesso! O programa agora irá iniciar a câmera automaticamente com os ajustes pré-definidos de acordo com o ambiente que for reconhecido.')

    teste_modulo = input('Deseja testar o módulo automático agora? (s/n): ')

    while teste_modulo != 's' and teste_modulo != 'n':
        print('\nOpção inválida, por favor escolha "s" para sim ou "n" para não.')
        teste_modulo = input('Deseja testar o módulo automático agora? (s/n): ')

    while True:
        os.system('cls')
        try: teste_modulo = teste_modulo.lower()

        except AttributeError:
            print('\nValor inválido, por favor escolha "s" para sim ou "n" para não.')
            teste_modulo = input('Deseja testar o módulo automático agora? (s/n): ')

        if teste_modulo == 's':
            print('Ajustando módulo automático pro ambiente atual...')
            print('Módulo automático concluído com sucesso! Você já pode tirar suas fotos com a qualidade máxima da câmera!')
            break
        elif teste_modulo == 'n':
            print('Teste do módulo automático cancelado. Configurações de fábrica mantidas.')
            break

    menu_principal()

# Função que encerra o programa:
def encerrando_programa():
    os.system('cls')
    print('Encerrando o programa...')
    exit()

# Função para voltar ao menu principal:
def menu_principal():
    voltar_ao_menu = input("\nDeseja voltar ao menu principal? (s/n): ")

    while voltar_ao_menu != 's' and voltar_ao_menu != 'n':
        print('\nOpção inválida, por favor escolha "s" para sim ou "n" para não.')
        voltar_ao_menu = input("Deseja voltar ao menu principal? (s/n): ")

    if voltar_ao_menu == 's':
        exibir_opcoes()
    else:
        encerrando_programa()

# Função que exibe as opções de programas disponíveis para o usuário escolher:
def exibir_opcoes():
    os.system('cls')
    print('Opções de programas disponíveis')  
    print('1. Verificar se a soma dos números é ímpar ou par: ')
    print('2. Exibir cardápio: ')
    print('3. Calcular a taxa de entrega: ')
    print('4. Calcular multa: ')
    print('5. Simulação do Módulo automático da câmera (JOVI)')
    print('0. Encerrar o programa: ')
    opcao_escolhida = input('\nEscolha uma das opções acima: ')
    
    while True:
        try:
            opcao_escolhida = int(opcao_escolhida)
            if opcao_escolhida < 0 or opcao_escolhida > 5:
                print('Opção inválida, por favor escolha uma opção entre 0 e 5.')
                opcao_escolhida = input('\nEscolha uma das opções abaixo: ')
            else:
                break
        except ValueError:
            print('\nOpção inválida, por favor escolha uma opção entre 0 e 5.')
            opcao_escolhida = input('Escolha uma das opções abaixo: ')
    
    if opcao_escolhida == 1:
        calcular_impar_ou_par()
    elif opcao_escolhida == 2:
        cardapio()
    elif opcao_escolhida == 3:
        calcular_taxa()
    elif opcao_escolhida == 4:
        calcular_multa()
    elif opcao_escolhida == 5:
        modulo_automatico_inicial()
    elif opcao_escolhida == 0:
        encerrando_programa()

# Função principal que inicia o programa e exibe as opções para o usuário escolher:
def main():
    if __name__ == "__main__":
        os.system('cls')
    exibir_opcoes()

# Chamando a função principal para iniciar o programa:
main()