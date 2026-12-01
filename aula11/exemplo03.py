# Executar por 3 vezes
for i in range(3):
    print('\nMédia de produção por funcionários')
    print(30*"=")

    try:
        total_produtos = float(input('Vendidos:'))
        vendedores = int(input('Qtd de vendedores: '))

        media = total_produtos / vendedores
        print(f'Média: {media}')

    except (ValueError, ZeroDivisionError):
        print('Erro: não digite letras e nem Zero para vendedores!')

    except KeyboardInterrupt:
        print('\nPrograma encerrado pelo usuário!')

