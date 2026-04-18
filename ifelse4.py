'''
4-  Escreva um programa que vai perguntar ao usuário um número e imprimirá o dia da semana correspondente 
a esse número (1 = domingo, 2 = segunda, etc), ou dizer se o número digitado é inválido.
'''
num = int(input("Digite um número de 1 a 7: "))
if num == 1:
    print("Domingo")
elif num == 2:
    print("Segunda-feira")
elif num == 3:
    print("Terça-feira")
elif num == 4:
    print("Quarta-feira")
elif num == 5:
    print("Quinta-feira")
elif num == 6:
    print("Sexta-feira")
elif num == 7:
    print("Sábado")
else:
    print("Número inválido.")
