'''
3- Faça um programa que leia três notas de um aluno, calcule sua média aritmética e imprima
 uma mensagem dizendo se o aluno foi aprovado, reprovado ou deverá fazer prova final. O critério de aprovação é o seguinte: 
aprovado (média ≥ 7); 
reprovado (média < 3);
prova final ( 3 ≤ média < 7).
'''
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

if media >= 7:
    print("O aluno foi aprovado.")
elif media < 3:
    print("O aluno foi reprovado.")
else:
    print("O aluno deverá fazer prova final.")