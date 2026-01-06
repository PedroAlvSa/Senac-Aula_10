def soma(n1, n2):
    t = n1 + n2
    return t


lst_num = []


for n in range(3):
    try:
        num1 = float(input('Digite o primeiro número: '))
        num2 = float(input('Digite o segundo número: '))
        total = soma(num1, num2)  
    except (ValueError, TypeError):
        print('Digite apenas números')
        break
    except KeyboardInterrupt:
        print('Operação finalizada pelo o usuário')
    else:
        lst_num.append(total)        
print(lst_num) 
