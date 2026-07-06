# Exemplos sobre Números Flutuantes
# # %s texto
# %d inteiro
# %f ponto flutuante/ real

# numero_gigante = 1.23456789
# print(Número gigante formatado: %.2f % (numero_gigante))
# numero gigante formatado: 1.12

# Valores Booleanos

# valor = True
# print ("o valor é %s" % (valor))
# print ("o valor é %d" % (valor))
# o valor é True
# o valor é 1

# Valor decimal
# decimal = 23.4566
# print("a parte inteira é %d" % (decimal))
# a parte inteira é 23

# Caractere especial
# print("Olá, assim se quebra uma linha,\nentendeu?")
# pode usar também \t para fazer uma tabulação


# Atividade: Escreva e formate a data em que você nasceu no formato dia/mes/ano.
# Não esqueça de criar 3 variaveis para guardar dia, mes e ano.

dia = 21
mês = 4
ano = 1996
data = "eu nasci em %d/%d/%d" % (dia, mês, ano)
print(data)


# Escreva e formate a hora e minuto atual
# Não esqueça de criar duas variaveis para guardar hora e minuto.

horas = 10
minutos = 37
print("Agora são %d horas e %d minutos" % (horas, minutos))


# Escreva um programa que tenha o número PI, que deve ter o valor exato
# de 3.141516171. Agora formate esse número para ter apenas 5 casas decimais.

Pi= 3.141516171
Pi_formatado ='O Pi é normalmente exibido com %.5f' % (Pi)
print(Pi_formatado)
 
