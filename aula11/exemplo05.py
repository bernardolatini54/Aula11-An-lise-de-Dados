print('\nMédia de produção por funcionários')
print(30*"=")

try:
    total_produtos = float(input('Vendidos:'))
    vendedores = int(input('Qtd de vendedores: '))
    media = total_produtos / vendedores

except Exception as e:
    print(f'Erro inesperado! {e}')

else:
    print(30*"=")
    print(f'Média: {media}')

finally:
    print(f'Operação finalizada!')

print('\nPrograma encerrado!')