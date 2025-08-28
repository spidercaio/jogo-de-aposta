import random
ganho = 0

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

def ganhos(resultado):
	global ganho
	if resultado:
		ganho += 10
	else:
		ganho = 0
	return ganho
                                                                            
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
		continuae = input(f"Que pena,você errou! Agora você tem R${lucro} Deseja continuar?").strip().lower()
		if continuae == "sim":
			palpite = chutando()
			check(palpite, real)
		else:
			print("Encerrando programa...")

main()