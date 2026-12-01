print("""
========================================
            CAIXA ELETRÔNICO
========================================
""")

try:
    saldo = 1000
    
    saque = float(input('Informe o valor para o saque: R$ '))

except ValueError:
    print(f'Erro: informe apenas números!')

except KeyboardInterrupt:
    print(f'Operação finalizada pelo usuário.')

else:
    if saque > saldo:
        print('\nSaldo insuficiente.')
    
    elif saque < 10:
        print('\nO valor precisa ser a partir de R$ 10.00!')

    else:
        # saldo = saldo - saque
        saldo -= saque
        print('Saldo realizado!')
        print(f'Saldo restante: R$ {saldo}')

finally:
    print('Operação finalizada!')