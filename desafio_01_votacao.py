votos = []

print("=== Sistema de Votação de Representantes ===")
print("Candidatos: ")
print("1. Ana")
print("2. Bruno")
print("3. Carlos")
print("Digite o nome do candidato (digite fim para encerrar): \n")

while True:
    voto = input("Digite seu voto: ").strip().capitalize()
    
    if voto == "Fim":
        break
    elif voto == "Ana" or voto == "Bruno" or voto == "Carlos":
        votos.append(voto)
        print("Voto registrado!\n")
    else:
        print("Candidato inválido! Vote em Ana, Bruno ou Carlos.\n")

print("\n=== Resultado da Votação ===")
print("Total de votos:", len(votos))

votos_ana = votos.count("Ana")
votos_bruno = votos.count("Bruno")
votos_carlos = votos.count("Carlos")

print("Ana:", votos_ana, "voto(s)")
print("Bruno:", votos_bruno, "voto(s)")
print("Carlos:", votos_carlos, "voto(s)")

maior = votos_ana
if votos_bruno > maior:
    maior = votos_bruno
if votos_carlos > maior:
    maior = votos_carlos

vencedores = []
if votos_ana == maior:
    vencedores.append("Ana")
if votos_bruno == maior:
    vencedores.append("Bruno")
if votos_carlos == maior:
    vencedores.append("Carlos")

print()

if len(vencedores) == 1:
    print("Vencedor:", vencedores[0])

else:
    print("Empate entre:", vencedores)
    print("\n=== Abrindo segunda votação entre os empatados ===\n")
    print("Candidatos:", vencedores)
    print("Digite 'fim' para encerrar a votação.\n")

    votos_2 = []

    while True:
        voto = input("Digite seu voto: ").strip().capitalize()

        if voto == "Fim":
            break
        elif voto in vencedores:
            votos_2.append(voto)
            print("Voto registrado!\n")
        else:
            print("Candidato inválido! Escolha entre:", vencedores, "\n")

    print("\n=== Resultado da Segunda Votação ===")
    print("Total de votos:", len(votos_2))

    contagens_2 = []
    for candidato in vencedores:
        contagens_2.append(votos_2.count(candidato))

    for i in range(len(vencedores)):
        print(vencedores[i] + ":", contagens_2[i], "voto(s)")

    maior_2 = contagens_2[0]
    for contagem in contagens_2:
        if contagem > maior_2:
            maior_2 = contagem

    vencedores_2 = []
    for i in range(len(vencedores)):
        if contagens_2[i] == maior_2:
            vencedores_2.append(vencedores[i])

    print()

    if len(vencedores_2) == 1:
        print("Vencedor:", vencedores_2[0])
    else:
        print("Empate novamente entre:", vencedores_2)
        print("Recomenda-se um novo critério de desempate.")