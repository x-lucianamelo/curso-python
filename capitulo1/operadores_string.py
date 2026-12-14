texto1 = "Olá, "
texto2 = "mundo!"
texto3 = texto1 + texto2
print(texto3)

texto1 = 'olá'
texto1 += 'mundo'
print(texto1)

texto = "Python é incrível!,"
texto_repetido = texto * 3
print(texto_repetido)

texto = "exemplo"
print (texto[0])  # imprime a primeira letra
print (texto[1])  # imprime 

texto = "exemplo"
print (texto[1:3])  # imprime os três primeiros caracteres
print (texto[2:])   # impr


texto = "carro"
print (texto[-4])  # imprime a última letra
print (texto[-4:])  # impri
print (texto[-4:-2])  # imprime todos os caracteres, exceto o último        

texto = "metro"
print (texto[::-1])  # imprime os caracteres de índice 0

texto = "123"
texto = "1" + texto[1:]
print (texto)  # imprime "123"

texto = "abcdefg"
texto = texto [:3] + texto [4:]
print (texto)  # imprime "aceg"

texto1 = "Olá"
texto2 = "Olá"
igual = texto1 == texto2
print ("texto são iguais? ", igual)

print ("a" != "b")  # imprime True


# CRIE UMA ÚNICA STRING QUE CONTÊM SEU NOME E SOBRENOME, EM SEGUIDA USE O SLICING
# PARA SEPARAR O NOME EM UMA VARIÁVEL E O SEU SOBRENOME EM OUTRA.
# PRINTE ESSES VALORES.
nome_completo = "João Silva"
nome = nome_completo[:4]  # separa o nome
sobrenome = nome_completo[5:]  # separa o sobrenome
print("Nome:", nome)        
print("Sobrenome:", sobrenome)

#LEIA UMA STRING ATRAVÉS DO INPUT E RETIRE O ÚLTIMO CARACTERE
string = input("Digite um texto qualquer: ")
string = string [:-1]  # remove o último caractere
print(string)

# FAÇA UM PROGRAMA QUE LEIA UMA STRING ATRAVÉS DO INPUT E DIGA SE 
# ELA POSSUI UMA VOGAL.
texto = input("Digite uma palavra: ")
possui_vogal = ("a" in texto) or ("e" in texto) or ("i" in texto) or ("o" in texto) or ("u" in texto)
print ("A palavra possui vogal? ", possui_vogal)



# FAÇA UM PROGRAMA QUE INSIRA A PALAVRA "ABC" NA PRIMEIRA POSIÇÃO 
# DE UMA STRING LIDA POR INPUT.
texto = input("Digite uma palavra: ")
texto = "ABC" + texto [0:]  
print(texto)