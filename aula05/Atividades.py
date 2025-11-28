# ATIVIDADE 1

# nota = float(input('Informe e sua nota: '))

# if nota >= 8:
#     print('Aprovado')
# elif nota >=5 and nota <8:
#     print ('Recuperação')
# else:
#     print('Reprovado')


# ATIVIDADE 2

numero = float(input('Informe o número: '))

match numero:
    case p if p > 0:
        print('Numero positivo.')
    case n if n < 0:
        print ('Numero negativo.')
    case t if t == 0:
        print('Numero neutro.')