def Contabilizar_notas():
    while True:
        print ("")
        print ("Insira respectivamente p1 p2 e p3 com espaço")
        print ("Caso nao tenha nota bote um X no lugar do numero")

        notas = input("Digite aqui: ").split()

        print("")

        if len(notas) != 3:
            print("Erro tente novamente\n")
            continue

        skip = 0
        contador_x = 0
        for i in range(len(notas)):

            try:
                teste = float(notas[i])

                if i == 0 and 0 <= teste <= 10:
                    skip += 1
                elif i == 1 and 0 <= teste <= 6:
                    skip += 1
                elif i == 2 and 0 <= teste <= 4:
                    skip += 1
                
            except:
                if notas[i].lower() == "x":
                    skip += 1
                    contador_x += 1
                else:
                    pass
        
        if contador_x == 3:
            skip = 0

        if skip == 3:
            break

        print("")
        print("Erro repita por favor")
        print("")

    return notas

def encontrar_valores(meta, valores, extra=0):
    limites = [10, 6, 4]
    extra = int(extra)

    valores_normalizados = []
    for item in valores:
        if isinstance(item, str) and item.strip().lower() == "x":
            valores_normalizados.append("x")
        else:
            num = float(item)
            valores_normalizados.append(int(num) if num.is_integer() else num)

    indices_livres = [i for i, v in enumerate(valores_normalizados) if v == "x"]

    soma_atual = sum(
        v for i, v in enumerate(valores_normalizados) if i not in indices_livres
    )
    max_restante = sum(limites[i] for i in indices_livres)

    falta = max(0, meta - soma_atual)

    if falta > max_restante and indices_livres:
        return [0, 0, 0], 0, True

    resultado = list(valores_normalizados)
    for i in indices_livres:
        alocar = min(limites[i], falta)
        resultado[i] = int(alocar) if float(alocar).is_integer() else alocar
        falta -= alocar

    restante_extra = extra
    sem_espaco = False

    while restante_extra > 0:
        candidatos = [
            i for i in indices_livres
            if isinstance(resultado[i], (int, float)) and resultado[i] < limites[i]
        ]
        if not candidatos:
            sem_espaco = True
            break

        alvo = min(candidatos, key=lambda i: resultado[i] / limites[i])
        resultado[alvo] += 1
        restante_extra -= 1

    soma_total = sum(resultado)
    overflow = sem_espaco or soma_total > 20

    if overflow:
        return [0, 0, 0], 0, True

    return resultado, soma_total, False

print ("Escolha qual trimestre analisar")
print ("Digite 1, 2 ou 3")

while True:
    tri = int(input("insira: "))
    if tri >= 1 and tri <= 3:
        break

    else:
        print("Trimestre inexistente")

alltri = []
if 0 <= tri <= 3:
    for i in range(tri-1):
        while True:
            inp = (float(input(f"Digite a sua nota total do seu {i+1}º trimestre: ")))*2
            if 0 <= inp <= 20:
                alltri.append(inp)
                break
            print("Erro tente novamente")
    while len(alltri) != 2:
        alltri.append(14)

t1, t2 = alltri

saldo_t1 = t1 - 14
saldo_t2 = t2 - 14
saldo_acumulado = saldo_t1 + saldo_t2

if saldo_acumulado < 0:
    meta = 14 + abs(saldo_acumulado)
    extra = 0
else:
    meta = 14
    extra = int(saldo_acumulado)

notas = Contabilizar_notas()
notasfinais, somadasnotas, overflow = encontrar_valores(meta, notas, extra)

print(notasfinais)
print(somadasnotas)
print(overflow)