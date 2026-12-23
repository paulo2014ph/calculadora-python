numero1=float(input("Digite o primeiro número") )
numero2=float(input("Digite o segundo número") ) 
escolha=input ("somar ou subtrair ou dividir ou porcentagem?")
if escolha == "somar":
    resultado=numero1+numero2
    print ("O resultado é:", resultado)
elif escolha== "subtrair": 
    resultado=numero1-numero2
    print ("O resultado é:", resultado)
elif escolha== "dividir":
    if numero2==0:
        print("Não é possível dividir por zero")
    else:
        resultado = numero1 / numero2
        print("O resultado é:", resultado)
elif escolha== "porcentagem": 
    resultado=(numero1 * numero2) / 100
    print ("O resultado é:", resultado)