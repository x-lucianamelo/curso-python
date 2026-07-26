# 1. Crie um programa que possui uma variável do "tipo string"
# contendo um número que indique quanto voce tem no banco.
# Em seguida, desconte mil deste valor e mostre na saída do programa.

saldo_em_texto = "4500.45"
saldo = float (saldo_em_texto)
total = saldo - 1000
print ("Meu saldo bancário é: %.2f" % (total))      



# 2. Crie um programa que indique se seu saldo bancário está zerado
# (valor lógico). Declare uma variável para guardar seu saldo bancário.


saldo_bancario = 2000.4
esta_zerado = not bool (saldo_bancario)   #variável lógica
print("Saldo zerado:", esta_zerado)





# 3. Crie um programa que contenha sua altura, mas deve somente mostrar a parte inteira de sua altura na saída do programa,
# pois queremos uma estimativa.

altura = 1.70
altura_inteira = int (altura)
print("Tenho pelo menos %i metros de altura" % (altura_inteira))