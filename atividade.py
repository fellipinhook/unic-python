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

while True:
    print("\n--- CALCULADORA ---")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "5":
        break

    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))

    if opcao == "1":
        print("Resultado:", somar(a, b))
    elif opcao == "2":
        print("Resultado:", subtrair(a, b))
    elif opcao == "3":
        print("Resultado:", multiplicar(a, b))
    elif opcao == "4":
        print("Resultado:", dividir(a, b))
    else:
        print("Opção inválida")
        
        import psutil
import time

while True:
    mem = psutil.virtual_memory()

    total = mem.total / (1024**2)
    usado = mem.used / (1024**2)
    livre = mem.available / (1024**2)

    print("\n--- MEMÓRIA RAM ---")
    print(f"Total: {total:.2f} MB")
    print(f"Usado: {usado:.2f} MB")
    print(f"Livre: {livre:.2f} MB ({mem.percent}% usada)")

    time.sleep(2)
    import psutil
import time

while True:
    mem = psutil.virtual_memory()

    total = mem.total / (1024**2)
    usado = mem.used / (1024**2)
    livre = mem.available / (1024**2)

    print("\n--- MEMÓRIA RAM ---")
    print(f"Total: {total:.2f} MB")
    print(f"Usado: {usado:.2f} MB")
    print(f"Livre: {livre:.2f} MB ({mem.percent}% usada)")

    time.sleep(2)
    import psutil
import time

limite = float(input("Digite o limite de uso (%): "))

try:
    while True:
        mem = psutil.virtual_memory()

        print(f"Uso atual: {mem.percent}%")

        if mem.percent > limite:
            print("⚠ ALERTA: Uso de RAM alto!")

        time.sleep(2)
except KeyboardInterrupt:
    print("\nPrograma encerrado")
    import psutil

limite = 10  # %

print("\n--- PARTIÇÕES CRÍTICAS ---")

for part in psutil.disk_partitions():
    try:
        uso = psutil.disk_usage(part.mountpoint)

        livre_percent = 100 - uso.percent

        if livre_percent < limite:
            print(f"\n⚠ {part.mountpoint}")
            print(f"Livre: {livre_percent}%")
    except:
        pass
    import psutil
import time

old = psutil.net_io_counters()

while True:
    time.sleep(1)
    new = psutil.net_io_counters()

    download = (new.bytes_recv - old.bytes_recv) / 1024
    upload = (new.bytes_sent - old.bytes_sent) / 1024

    print(f"Download: {download:.2f} KB/s | Upload: {upload:.2f} KB/s")

    old = new
    import psutil
import time
from datetime import datetime

try:
    while True:
        uso_cpu = psutil.cpu_percent(interval=1)
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("cpu_log.txt", "a") as arquivo:
            arquivo.write(f"{agora} - CPU: {uso_cpu}%\n")

        print(f"{agora} - CPU: {uso_cpu}%")

        time.sleep(5)

except KeyboardInterrupt:
    print("\nPrograma encerrado")
    import psutil
import platform

print("\n--- INFORMAÇÕES DO PROCESSADOR ---")

# Nome/modelo
print("Processador:", platform.processor())

# Núcleos
print("Núcleos físicos:", psutil.cpu_count(logical=False))
print("Núcleos lógicos:", psutil.cpu_count(logical=True))

# Frequência
freq = psutil.cpu_freq()
if freq:
    print(f"Frequência atual: {freq.current:.2f} MHz")
    print(f"Frequência máxima: {freq.max:.2f} MHz")

# Número de série (difícil pegar)
try:
    import cpuinfo
    info = cpuinfo.get_cpu_info()
    serial = info.get("serial_number", None)

    if serial:
        print("Número de série:", serial)
    else:
        print("Número de série: não disponível neste sistema")
except:
    print("Número de série: não foi possível obter (limitação do sistema)")
    import psutil

# OBS:
# Dispositivos de E/S incluem:
# - Entrada: teclado, mouse
# - Saída: monitor, impressora
# - Entrada/Saída: HD, SSD, pendrive

particoes = psutil.disk_partitions()

print("\n--- DISPOSITIVOS DISPONÍVEIS ---")
for i, part in enumerate(particoes):
    print(f"{i} - {part.device} ({part.mountpoint})")

opcao = int(input("\nEscolha um dispositivo: "))

if 0 <= opcao < len(particoes):
    part = particoes[opcao]
    uso = psutil.disk_usage(part.mountpoint)

    print("\n--- INFORMAÇÕES ---")
    print("Dispositivo:", part.device)
    print("Ponto de montagem:", part.mountpoint)
    print(f"Total: {uso.total / (1024**3):.2f} GB")
    print(f"Usado: {uso.used / (1024**3):.2f} GB")
    print(f"Livre: {uso.free / (1024**3):.2f} GB")
    print(f"Uso: {uso.percent}%")
else:
    print("Opção inválida")
    import psutil
import time
import os

old_net = psutil.net_io_counters()

try:
    while True:
        os.system("cls" if os.name == "nt" else "clear")

        # CPU
        cpu = psutil.cpu_percent()

        # RAM
        mem = psutil.virtual_memory()
        ram_usada = mem.used / (1024**2)

        # Disco (primeira partição)
        disco = psutil.disk_usage('/')
        livre = disco.free / (1024**3)

        # Rede
        new_net = psutil.net_io_counters()
        download = (new_net.bytes_recv - old_net.bytes_recv) / 1024
        upload = (new_net.bytes_sent - old_net.bytes_sent) / 1024
        old_net = new_net

        print("===== MONITOR DO SISTEMA =====\n")
        print(f"CPU: {cpu}%")
        print(f"RAM usada: {ram_usada:.2f} MB ({mem.percent}%)")
        print(f"Disco livre: {livre:.2f} GB")
        print(f"Download: {download:.2f} KB/s")
        print(f"Upload: {upload:.2f} KB/s")

        time.sleep(2)

except KeyboardInterrupt:
    print("\nPrograma encerrado")