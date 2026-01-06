lst_vendas = []
resposta = 's'
venda = 1
tentativa = 1

while resposta != 'n':
    try:
        valor = float(input(f'Informe a {venda}ª venda: '))
    except (ValueError, TypeError):
        print('Informe apenas números')
    except KeyboardInterrupt:
        print('Informe apenas números')
        break
    else:
        lst_vendas.append(valor)
        resposta = input('Deseja continuar [s/n]? ')[0].lower()
        venda += 1
    finally:
        print(f'Tentativa {tentativa}')
        tentativa += 1
print('Finalizado')      