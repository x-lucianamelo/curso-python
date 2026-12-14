print ("Isto está fora dos ifs")
if (True):
    print ("Este código vai ser executado")

    print ("Isto está fora dos ifs")

    if (False):
        print ("Este código não vai ser executado")

        print ("Isto está fora dos ifs")

        valor1 = 10
        valor2 = 10
        sao_iguais = (valor1 == valor2)
if ("sao_iguais"):
    print ("Os valores são iguais")

    if (10 != 20):
        print ("São diferentes 1")

    if (10 != 10):
        print ("São diferentes 2")



    if ("olá" != "alo"):
        print ("São diferentes 3")


nome = input ("Digite seu nome")
if "a" in nome:
    print ("Seu nome possui a letra a")




    numero = 9
    if (numero > 10):
        print ("O número é maior que 10")
    else:
        print ("O número é maior que 10")



        numero = 10
    if numero % 2 == 0:
            print ("O número é par")
    else:
            print ("O número é ímpar")

    valor = 11
    if valor > 0 and valor < 10:
        print (valor)
    else:
            print ("Valor não aceito")

            texto = "ab"
    if len(texto) == 1:
                print ("O texto possui 1 caractere")
    else:
                print ("não tem 1 caractere")


numero = 1
if numero == 1 or numero == 0:
    print ("É 1 ou 0")


numero = 11
condicao = numero > 10 or numero < -10
if condicao:
   print ("O número é maior que 10")


numero = 11
if numero < 10:
    print ("Menor que 10")
elif numero < 100:
      print ("Menos que 100")
elif numero <= 1000:
    print ("Menor ou igual a 1000")
else:
    print ("Nenhuma das condições acima")
    
    
numero = 3
resultado = "Um" if numero == 1 else "Dois" if numero == 2 else "Três"
print (resultado)


# Crie um programa que receba o seu saldo bancário e o quanto voce deve. 
# Em seguida, o programa deve dizer se voce tem saldo positivo ou negativo.
saldo_bancario = input ("Digite seu saldo bancário: ")
valor_devido_entrada = input ("Digite o valor que você deve: ")
saldo = float(saldo_bancario)
devido = float (valor_devido_entrada)
valor_total = saldo - devido
if valor_total >= 0:
    print ("Seu saldo é positivo, voce tem R$ %.2f" % valor_total)
else:
    print ("Seu saldo é negativo, voce deve R$ %.2f" %(valor_total))


# Crie um programa que possui uma variavel que guarde seu CPF e que guarde 
# uma senha de sua escolha. Em seguida, receba por input uma senha do usuário.
# Caso a senha recebida seja a correta, mostre o CPF,
# caso contrário, mostre uma mensagem de erro dizendo que está incorreta.

senha = "123456"
cpf = "123.456.789-10"
senha_usuario = input ("Digite sua senha: ")
if senha_usuario == senha:
    print ("Senha correta, seu CPF é: %s" % (cpf))
else:
    print ("Senha incorreta")
    
    


# CRIE UM PROGRAMA QUE FALE SOBRE SUA IDADE. AS REGRAS SÃO AS SEGUINTES
# VOCE DEVE RECEBER POR INPUT SUA IDADE, SE VOCE TIVER ATÉ TRES ANOS
# PRINTE QUE VOCE É UM BEBE, ATÉ 13 ANOS UMA CRIANÇA, ATÉ 18 ANOS UM ADOLESCENTE,
# ATÉ 65 ANOS ADULTO. EM NENHUM DESTES CASOS É UM IDOSO.

idade = int(input ("Digite sua idade: "))
if idade <= 3:
    print ("Você é um bebê")
elif idade <= 13:
    print ("Você é uma criança")
elif idade <= 18:
    print ("Você é um adolescente")
elif idade <= 65:
    print ("Você é um adulto")
else:
    print ("Você é um idoso")




# CRIE UM PROGRAMA QUE RECEBA DOIS NUMEROS, E TAMBÉM RECEBA DO USUÁRIO
# A OPERAÇÃO QUE DEVE SER FEITA, AS POSSIBILIDADESSÃO SOMA (+), SUBTRAÇÃO (-), MULTIPLICAÇÃO (*) E DIVISÃO (/).
# REALIZE A OPERAÇÃO ESCOLHIDA SOBRE OS DOIS NÚMEROS.

nume1 = float(input ("Digite o primeiro número: "))
nume2 = float(input ("Digite o segundo número: "))
operacao = input ("Digite a operação: ")

if operacao == "+":
    soma = nume1 + nume2
    print ("O resultado da soma é: ", soma)
elif operacao == "-":
    subtracao = nume1 - nume2
    print ("O resultado da subtração é: ", subtracao)
elif operacao == "*":
    multiplicacao = nume1 * nume2
    print ("O resultado da multiplicação é: ", multiplicacao)
elif operacao == "/": 
    if nume2 != 0:
        divisao = nume1 / nume2
        print ("O resultado da divisão é: ", divisao)
    else:
        print ("Operação inválida")