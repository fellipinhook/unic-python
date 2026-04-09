nome = input("Digite seu nome: ")
print("Olá,", nome, "!")
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

soma = n1 + n2

print("A soma é:", soma)
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("A média é:", media)
numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("O número é par")
else:
    print("O número é ímpar")
    numero = int(input("Digite um número: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)
    frase = input("Digite uma frase: ").lower()

vogais = "aeiou"
contador = 0

for letra in frase:
    if letra in vogais:
        contador += 1
print("Quantidade de vogais:", contador)
n = int(input("Quantos números você quer digitar? "))

while n <= 0:
    n = int(input("Digite um valor maior que 0: "))

numeros = []

for i in range(n):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

print("Maior:", max(numeros))
print("Menor:", min(numeros))
print("Média:", sum(numeros) / len(numeros))
import random

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    palpite = int(input("Tente adivinhar o número (1 a 100): "))
    tentativas += 1

    if palpite == numero_secreto:
        print("Acertou!")
        print("Tentativas:", tentativas)
        break
    elif palpite < numero_secreto:
        print("Maior!")
    else:
        print("Menor!")
        def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Erro: divisão por zero"

print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")

opcao = int(input("Escolha uma opção: "))

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

if opcao == 1:
    print("Resultado:", somar(n1, n2))
elif opcao == 2:
    print("Resultado:", subtrair(n1, n2))
elif opcao == 3:
    print("Resultado:", multiplicar(n1, n2))
elif opcao == 4:
    print("Resultado:", dividir(n1, n2))
else:
    print("Opção inválida")