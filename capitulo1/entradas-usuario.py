# Crie um programa que leia por input dois números e realize 
# a divisão entre ambos. Formate o print para mostrar o cálculo completo.

num1 = input("Insira o primeiro número: ")
num2 = input("Insira o segundo número: ")
divisão = float(num1) / float(num2)
print("%s por %s é: %.2f" % (num1, num2, divisão))





# Crie um programa que mostre o dia, mes, ano, hora,
# minuto e segundos inseridos pelo usuário. Formate o valor.

Dia = input("Insira o dia: ")
Mes = input("Insira o mês: ")
Ano = input("Insira o ano: ")
Hora = input("Insira a hora: ")
Minuto = input("Insira o minuto: ")
Segundo = input("Insira o segundo: ")
print("Data e hora inserida: %s/%s/%s %s:%s:%s" % (Dia, Mes, Ano, Hora, Minuto, Segundo))