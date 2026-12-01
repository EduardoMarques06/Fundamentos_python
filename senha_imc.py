# projeto IMC
# Autor: Eduardo Marques

senha = input("Digite sua senha: ")
if senha == "batata":

 nome = input("Digite seu nome: ")
 peso = float(input("Digite seu peso em kg: "))
 altura = float(input("Digite sua altura: "))
 imc = peso / (altura * altura)
 print(f"{nome}")
 print(f'Seu IMC é: {imc:.2f}')
 if imc < 18.5:
    print("baixo do peso normal")
 elif imc <= 24.9:
    print("peso normal")
 elif imc <= 29.9:
    print("acima do peso")
 elif imc <= 34.9:
    print("obesidade grau 1")
 elif imc <= 39.9:
    print("obesidade grau 2")
 else:
    print("obesidade grau 3")
else:
    print("Senha incorreta. Acesso negado.")

#print("Seu IMC é : ", f"{imc}")




