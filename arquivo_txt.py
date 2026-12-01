
# arquivo = open("arquivo.txt", "w")
# arquivo.write("Ana Quelle Pimentel da silva\n")
# arquivo.write("David Marralley Souza Santos\n")
# arquivo.write("Elainy Mikely Barbbosa de Jesus\n")
# arquivo.write("Gustavo dos Santos de Oliveira\n")
# arquivo.write("Mário Aparecido Gonçalves Novaes\n")
# arquivo.close()

#a+ - acumula
arquivo = open("alunos.txt", "a+")
arquivo.write("Ana Quelle Pimentel da silva\n")
arquivo.write("David Marralley Souza Santos\n")
arquivo.write("Elainy Mikely Barbbosa de Jesus\n")
arquivo.write("Gustavo dos Santos de Oliveira\n")
arquivo.write("Icaro Eduardo Pereira da Cruz\n")
arquivo.write("Jessica Stefany Santos Duarte\n")
arquivo.close()

#Estrutura with com acentuação
with open("alunos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Mário Aparecido Gonçalves Novaes\n")
    arquivo.write("Ana Quelle Pimentel da silva\n")
    arquivo.write("David Marralley Souza Santos\n")
    arquivo.write("Elainy Mikely Barbbosa de Jesus\n")
    arquivo.write("Gustavo dos Santos de Oliveira\n")
    arquivo.write("Icaro Eduardo Pereira da Cruz\n")
    arquivo.write("Jessica Stefany Santos Duarte\n")

#fazendo uma leitura
with open("alunos.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())  # strip() remove espaços em branco no início e no final da linha