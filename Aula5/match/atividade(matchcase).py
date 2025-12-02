# # ATIVIDADES

#       ## atividade 1

# numero = int(input('informe o numero: '))
# match numero:
#     case numero if numero == 0:
#         print('NEUTRO')
#     case numero if numero > 0:
#         print('POSITIVO')
#     case numero if numero < 0:
#         print('NEGATIVO')

#       ## atividade 2

# valor = float(input('informe o valor: '))

# match valor:
#     case valor if valor < 100:
#         print('VENDA PEQUENA.')
#     case valor if 100 <= valor < 500:
#         print('VENDA MEDIA.')
#     case valor if valor >= 500:
#         print('VENDA GRANDE!')

#        ## atividade 3

# print('\n[1] Criar usuario \n[2] Editar usuario \n[3] Visualizar usuario \n[4] Deletar usuario')

# opção = int(input('ESCOLHA A OPÇÃO: '))

# match opção:
#     case 1:
#         print('OPCAO1 CRIADO USUARIO...')
#     case 2:
#         print('OPCAO2 EDITANDO USUARIO...')
#     case 3:
#         print('OPCAO3 VISUALIZANDO USUARIO...')
#     case 4:
#         print('OPCAO4 DELETANDO USUARIO...')
#     case _:
#         print('OPCAO NAO RECONHECIDA')

         ## atividade 4

# valor = float(input('Digite o valor da compra: '))

# print(f'O valor é R$ {valor}')

# print('\n[1] pix (-12%) \n[2] debito (-8) \n[3] credito (+7) \n[4] dinheiro (-15)')

# opcao = float(input('Digite sua opção de pagamento: '))

# match opcao:
#     case 1:
#         desconto = valor * 0.12
#         valorfinal = valor - desconto
#         print(f'PIX \nO valor é de R$ {valor} \nDesconto de R$ {desconto} \nO valor final é de R$ {valorfinal}')
#     case 2:
#         desconto = valor * 0.08
#         valorfinal = valor - desconto
#         print(f'DEBITO \nO valor é de R$ {valor} \nDesconto de R$ {desconto} \nO valor final é de R$ {valorfinal}')
#     case 3:
#         desconto = valor * 0.07
#         valorfinal = valor + desconto
#         print(f'CREDITO \nO valor é de R$ {valor} \nAcrescimo de R$ {desconto} \nO valor final é de R$ {valorfinal}')
#     case 4:
#         desconto = valor * 0.15
#         valorfinal = valor - desconto
#         print(f'DINHEIRO \nO valor é de R$ {valor} \nDesconto de R$ {desconto} \nO valor final é de R$ {valorfinal}')
#     case _:
#         print('OPÇÃO INVALIDA!')
    
        ## atividade 5

# codigo = int(input('Informe o codigo: '))

# match codigo:
#     case 1:
#         print('SUL')
#     case 2:
#         print('NORTE')
#     case 3:
#         print('LESTE')
#     case 4:
#         print('OESTE')
#     case 5 | 6:
#         print('NORDESTE')
#     case 7 | 8 | 9:
#         print('SUDESTE')
#     case 10:
#         print('CENTRO OESTE')
#     case 11:
#         print('NOROESTE')
#     case _:
#         print('IMPORTADO')

       ## atividade 6

# valor = int(input('digite o valor: '))

# print (f'O valor é de {valor}')

# print ('Informe a forma de pagamento \n[1]À vista \n[2]Pix \n[3]Debito \n[4]Credito \n[5]Cheque')

# opcao = int(input('Escolha sua opçao de pagamento: '))

# match opcao:
#     case 1:
#         desconto = valor * 0.10
#         valorfinal = valor - desconto
#         print (f'Pagamento à vista no valor de R$ {valor} \nDesconto de 10% (R$ {desconto}) \nTotal R$ {valorfinal}')
#     case 2:
#         print (f'Pagamento no PIX no valor de R$ {valor}')
#     case 3:
#         acrescimo = valor * 0.05
#         valorfinal = valor + acrescimo
#         print (f'Pagamento em débito no valor de R$ {valor} \nAcréscimo de 5% (R$ {acrescimo}) \nTotal R$ {valorfinal}')
#     case 4:
#         acrescimo = valor * 0.12 
#         valorfinal = valor + acrescimo
#         print (f'Pagameto em crédito no valor de R$ {valor} \nAcréscimo de 12 (R$ {acrescimo}) \nTotal R$ {valorfinal}')    
#     case 5:
#         acrescimo = valor * 0.08
#         valorfinal = valor + acrescimo
#         print (f'Pagameto em cheque no valor de R$ {valor} \nAcréscimo de 8 (R$ {acrescimo}) \nTotal R$ {valorfinal}')   
 



