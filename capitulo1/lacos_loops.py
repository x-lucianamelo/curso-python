interacao = 10
while interacao > 0:
    print ("interação: ", interacao)
    interacao -= 1
    print ("Encerrou")
    
    
    
    indice = 10
    print ("início do loop")
    while indice >= 2:
        resto = indice % 2
        if resto == 0:
            print ("O número %d é par" % (indice))
        else:
            print ("O número %d é ímpar" % (indice))
        indice -= 1
        print ("Fim do loop")
        
        
        soma = 0
        numeros_lidos = 0
        while numeros_lidos < 5:
            num_str = input ("Digite um número: ")
            num_lido = float (num_str)
            soma += num_lido
            numeros_lidos += 1
            print ("A soma é %.2f" % (soma))