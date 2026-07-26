# entrada de dados (inputs)

produto = input('Digite o nome do produto:')
categoria = input('Digite o nome da categoria:') 
qtd = input('Digite a quantidade em estoque') 

# logica

if produto and categoria and qtd:
    qtd = int(qtd) 
    if categoria == 'medicamentos':
        if qtd < 75 : 
            print(f'solicitar compra de {produto}. quantidade mínima para estoque 75. apenas {qtd} no estoque')
    elif categoria == 'limpeza':
        if qtd < 30 :
           print(f'solicitar compra de {produto}. quantidade mínima para estoque 30. apenas {qtd} no estoque')
    else:
        if qtd < 50 :
            print(f'solicitar compra de {produto}. quantidade mínima para estoque 50. apenas {qtd} no estoque')  
