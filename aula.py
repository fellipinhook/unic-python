f1 = int(input("Faltas 1º bimestre: "))
f2 = int(input("Faltas 2º bimestre: "))

total = f1 + f2

print("Total de faltas:", total)
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

soma = n1 + n2 + n3

print("Soma:", soma)
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

media = (n1 + n2 + n3) / 3

print("Média:", media)
horas = float(input("Digite as horas: "))

minutos = horas * 60

print("Em minutos:", minutos)
c = float(input("Temperatura em Celsius: "))

f = 32 + 1.8 * c

print("Fahrenheit:", f)
import math

a = float(input("Lado A: "))
b = float(input("Lado B: "))

h = math.sqrt(a**2 + b**2)

print("Hipotenusa:", h)
A = int(input("A: "))
B = int(input("B: "))
C = int(input("C: "))
D = int(input("D: "))

media = (A*3 + B*4 + C*2 + D*5) / 14

print("Média:", media)
A = int(input("A: "))
B = int(input("B: "))
C = int(input("C: "))
D = int(input("D: "))

media = (A*7 + B*3 + C*4 + D*2) / 16

print("Média:", media)
prestacao = float(input("Valor da prestação: "))
taxa = float(input("Taxa (%): "))
dias = int(input("Dias de atraso: "))

nova = prestacao + (prestacao * taxa * dias) / 100

print("Nova prestação:", nova)
r = float(input("Raio: "))
h = float(input("Altura: "))

pi = 3.14
volume = pi * r**2 * h

print("Volume:", volume)
r = float(input("Raio: "))
h = float(input("Altura: "))

pi = 3.14
volume = (pi * r**2 * h) / 3

print("Volume:", volume)
r = float(input("Raio: "))
h = float(input("Altura: "))

pi = 3.14
area = 2 * pi * r**2 + 2 * pi * r * h

print("Área:", area)
