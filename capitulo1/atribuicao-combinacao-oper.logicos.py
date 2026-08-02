# Crie um programa que responda se você foi aprovado numa prova.
# Você somente foi aprovado numa prova se sua média for maior ou igual que 7
# ou se sua nota no exame for maior ou igual a 5. Leia esses valores no input.

media_input = input("Digite sua média na prova: ")
exame_input = input("Digite sua nota no exame: ")
media_prova = int(media_input)
nota_exame = int(exame_input)
aprovado = (media_prova >= 7 or nota_exame >= 5)
print("Aprovação: ", aprovado)



# Crie um programa que diga se a senha está correta e portanto você tem acesso ao sistema.
# A senha deverá ser salva no código, e a tentativa deve ser lida por input.

senha_tentativa = input("Digite a senha: ")
senha_padrao = "123456"
print("Senha está correta? ", senha_tentativa == senha_padrao)