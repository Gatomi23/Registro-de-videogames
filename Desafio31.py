# Objetivo
# Criar um sistema para cadastrar jogos e armazenar os dados em JSON.
# Cada jogo deverá possuir:
# - Nome.
# - Gênero.
# - Ano de lançamento.
# - Nota que você atribui ao jogo.
# Requisitos
# - Cadastrar vários jogos.
# - Armazenar os registros em jogos.json.
# - Usar json.dump() para salvar.
# - Usar json.load() para carregar os dados.
# - Listar todos os jogos cadastrados.
# - Os registros precisam continuar existindo mesmo depois que o programa for fechado.
# praticar: listas, dicionários, JSON, arquivos, loops e funções.
import json
endereço = r"C:\Users\Andra\OneDrive\Desktop\MP3\Registro de jogos\jogos.json"
pagamento = r"C:\Users\Andra\OneDrive\Desktop\MP3\Registro de jogos\Pagamento.json"
acumulo = registro = apagando = total = 0
try:
    with open(endereço, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
except FileNotFoundError:
     dados = []

try:
    with open(pagamento, "r", encoding="utf-8") as arquivo:
        pagar = json.load(arquivo)
except FileNotFoundError:
    pagar = []

       
def novo_jogo(n, g, a, no):
    informação = {"nome": n, "genero": g, "ano de lançamento": a, "nota": no}
    dados.append(informação)
while True: 
    print("""    [1] Registrar game
    [2] Ver registro de games
    [3] Apagar game
    [4] Sair""")
    opção = int(input("Escolha uma opçãp: "))
    if opção == 1:

        print("-==-==-==-> VIDEOGAMES <-==-==-==-")
        nome = str(input("Nome: ")).upper()
        genero = str(input("Genero: ")).upper()
        ano = int(input("Ano de lançamento: "))
        nota = float(input("Nota: "))
        novo_jogo(nome, genero, ano, nota)
        acumulo += 15
        registro += 1

    elif opção == 2:

        lendo = str(input("Deseja abrir e ler o arquivo? [S/N]")).strip().upper()[0]
        if lendo in "S":
            for c in dados:
                print(f'Nome: {c["nome"]} | Genero: {c["genero"]} | Ano de lançamento: {c["ano de lançamento"]} | Nota: {c["nota"]}')
        else:
            print("Muito obrigado pelo seu tempo!")
    
    elif opção == 3:

        qual = str(input("\nQual você deseja excluir?")).upper()
        for apagar in dados:
            if qual.upper() == apagar["nome"].upper():
                dados.remove(apagar)
                print("excluido com sucesso")
                break
        else:
            print("Não foi possivel encontrar esse jogo")

        acumulo += 20
        apagando += 1

    elif opção == 4:
        print("Obrigado pela preferencia!")
        break

    else:
        print("Opção invalida")
 
total = float(input(f"O total do serviço ficou {acumulo}R$, por favor digite o valor para pagar: "))
while total != acumulo:
    print(f"ERRO! o total é de R${acumulo} e não de R${total}R$, por favor faça o pagamento novamente")
    total = float(input("Digite o valor novamente: "))
else:
    print("\nPAGAMENTO REALIZADO COM SUCESSO")

informações_pagar = {"Total": total, "Registro": registro, "Apagar": apagando, "Lendo": "Por conta da casa"}
pagar.append(informações_pagar)

with open(pagamento, "w", encoding="utf-8") as pagando:
    json.dump(pagar, pagando, indent=4, ensure_ascii=False)

with open(endereço, "w", encoding="utf-8") as reforma:
    json.dump(dados, reforma, indent=4, ensure_ascii=False)




