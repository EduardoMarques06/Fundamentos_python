#autor: Eduardo Marques
#projeto: fatorial com loop while

num = int(input("Digite o fatorial desejado: "))
fatorial = 1
for i in range(1,num+1):
    fatorial = fatorial * i
    print(f"{fatorial}")

