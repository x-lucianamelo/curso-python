# Exemplos de Operadores Lógicos:

clima_bom = True
estou_disposto = True
vou_ao_mercado = clima_bom and estou_disposto
print("Vou ao mercado?" , vou_ao_mercado)

sei_programar = True
sei_investir = True
ganho_bom_salario = sei_programar or sei_investir
print("Terei um bom salário?", ganho_bom_salario)

porta_aberta = True
tem_chave = False
print("Estou trancado?",not porta_aberta and not tem_chave)

# Prioridade = Not, And, Or

#Atividade

# Crie um programa que diga "se você precisa ir ao mercado".
# Você precisa ir ao mercado se "faltar comida" ou "se for sábado"
# Mostre na saída do programa o valor lógico , indicando sim ou não.

falta_comida = False
e_sabado = True
vou_ao_mercado = falta_comida or e_sabado
print("Preciso ir ao mercado?" , vou_ao_mercado)

# Crie um programa que responda "se você pode atravessar a rua" na faixa de pedestres.
# Você pode atravessar a rua se o "sinal estiver vermelho"
# e se não houver nenhum carro vindo da direita" e "nem da esquerda"
# Mostre na saida do programa o valor lógico.


sinal_vermelho = True
carro_vindo_direita = False
carro_vindo_esquerda = False
pode_atravessar = sinal_vermelho and not carro_vindo_direita and not carro_vindo_esquerda
print("Posso atravessar a rua?", pode_atravessar)

