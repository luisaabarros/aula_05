# Área de acesso

# print('[1] Academia \n[2] Piscina \n[3] Estacionamento \n[4] VIP \n[5] [6] [7] Área Comum')
# codigo = int(input('Digite o códig: '))

# match codigo:
#     case 1:
#         print('Acesso a academia')
#     case 2:
#         print('Acesso a piscina')
#     case 3:
#         print('Acesso a estacionamento')
#     case 4:
#         print('Acesso VIP')
#     case 5 | 6 |8:
#         print('Area comum')
#     case _:
#         print('Opção invalida')


# Área de acesso 2

# print('[1] Academia \n[2] Piscina \n[3] Estacionamento \n[4] VIP \n[5] [6] [7] Área Comum')
# codigo = int(input('Digite o códig: '))

# match codigo:
#     case 1:
#         print('Acesso a academia')
#     case 2:
#         print('Acesso a piscina')
#     case 3:
#         print('Acesso a estacionamento')
#     case 4:
#         print('Acesso VIP')
#     case 5 | 6 |8:
#         print('Area comum')
#     case _:
#         print('Opção invalida')


# Maior idade
idade = int(input('Informe sua idade: '))

match idade:
    case i if i < 12:
        print('Criança')
    case i if 12 <= i < 18:
        print('Adolescente')
    case i if i >= 18:
        print('Adulto')
    case _:
        print('Valor inválido')