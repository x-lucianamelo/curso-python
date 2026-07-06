# Operadores Aritméticos

print(10 + 20)

numero= 10 + 10.5
print(numero)

# parte inteira de um resultado operando divisão:

numero = 10 // 3   #usando // o número sai inteiro
print(numero)   


#exponenciação

numero = 2**4 # 2 elevado a 4
print(numero)


# Ordem de Prioridade - Operadores
# 1. ** (exponenciação)
# 2.'*' (multiplicação)
# 3./ (divisão)
# 4.% (resto da divisão ou mod)
# 5. // (divisão inteira)

# Atividade: Crie um programa que possui duas variaveis, uma recebe o ano em que estamos 
# e a outra o ano que em que você nasceu.
# Em seguida subtraia ambas para receber uma estimativa de quantos anos você tem.

ano_atual = 2026
ano_nascimento = 1996
estimativa_idade= ano_atual - ano_nascimento
print("Devo ter %d anos" % (estimativa_idade))

#Crie um programa que faz a média aritmética entre três números.
# Estes números devem ser salvos em uma variável.

num1 = 10
num2 = 15
num3 = 20
media = (num1 + num2 + num3)/ 3
print("A média de %f" % (media))

# Crie um programa que calcule o IMC (Indice de Massa Corporal).
# O IMC é dado pelo peso em Kg dividido pela altura em metros elevado ao quadrado.
# Salvar esses valores em uma variavel

peso = 70
altura = 1.72
imc = peso // altura ** 2
print("O IMC é" , imc)

# Você tem um determinado número de ovos de Páscoa para dividir
# entre um determinado número de pessoas (duas variaveis iniciais).
# Determine quantos ovos ficarão por pessoa e quantos ovos sobrarão
# pois não puderam ser divididos igualmente
# Lembre que o número de ovos por pessoa é um número inteiro.

Ovos = 56
Pessoas = 3
print("Tenho icialmente %d ovos para %d pessoas" % (Ovos, Pessoas))
ovos_por_pessoas = Ovos // Pessoas
ovos_restantes= Ovos % Pessoas
print("Cada uma das %d pessoas terá %d ovos" % (Pessoas, ovos_por_pessoas))
print("Restou %d ovos que não puderam ser divididos" % (ovos_restantes))