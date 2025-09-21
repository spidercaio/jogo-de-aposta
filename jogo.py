import random
saldo = 10

def main():
    nsorteado = sorteado()
    chute = chutando()
    check(chute, nsorteado)

def sorteado():
    sorteio = random.randint(1,2)
    return sorteio

def chutando():
    chute = int(input("Escolha um número de 1 a 2: "))
    return chute

def aposta():
    global saldo
    valor = int(input(f"Quanto você deseja apostar? Você tem R${saldo} disponível. "))
    while valor > saldo:
        print("Saldo insuficiente")
        valor = int(input(f"Quanto você deseja apostar? Você tem R${saldo} disponível. "))
    return valor

def ganhos(resultado):
    global saldo
    valor_apostado = aposta()
    if resultado:
        saldo += valor_apostado
    else:
        saldo -= valor_apostado
    return saldo

def check(palpite, real):
    if palpite == real:
        ganhou = True
        lucro = ganhos(ganhou)
        print(f"Parabéns!O número certo era {real}! Agora você tem R${lucro}")
        continuac = input("Deseja continuar apostando?").strip().lower()
        if continuac == "sim":
            main()
        else:
            print("Encerrando o programa...")
    else: 
        ganhou = False
        lucro = ganhos(ganhou)
        if lucro <= 0:
            print("Você perdeu e não tem mais saldo para jogar. ")
        else:
            continuae = input(f"Que pena,você errou! Agora você tem R${lucro} Deseja continuar?").strip().lower()
            if continuae == "sim":
                palpite = chutando()
                check(palpite, real)
            else:
                print("Encerrando programa...")
main()
