from pokemon_game import *
from pessoa import *
import pickle


def escolher_pokemon_inicial(player):
    print(f'Olá {player}, você poderá escolher o Pokemon que irá lhe acompanhar durante essa jornada:')

    pikachu = PokemonEletrico('Pikachu', level=1)
    charmander = PokemonFogo('Charmander', level=1)
    squirtle = PokemonAgua('Squirtle', level=1)

    print("Você possui 3 escolhas:")
    print("1 - ",pikachu)
    print("2 - ",charmander)
    print("3 - ",squirtle)

    while True:
        escolha = input("Escolha o seu Pokemon:")

        if escolha == '1':
            player.capturar(pikachu)
            break
        elif escolha == '2':
            player.capturar(charmander)
            break
        elif escolha == '3':
            player.capturar(squirtle)
            break
        else:
            print("Escolha inválida!!")


def salvar_jogo(player):
    try:
        with open("database.db", "wb") as arquivo:
            pickle.dump(player, arquivo)
            print("Jogo salvo com sucesso!!")
    except Exception as error:
        print("Erro ao salvar o jogo")
        print(error)


def carregar_jogo():
    try:
        with open("database.db", "rb") as arquivo:
            pickle.load(arquivo)
            print("Loading feito com sucesso")
            return player
    except:
        print("Jogo não encontrado")



if __name__ == "__main__":
    print("------------------------------------------------------------------")
    print("            Seja bem vindo ao Pokemon RPG Pythônico")
    print("------------------------------------------------------------------")

    player = carregar_jogo()

    if not player:
        nome = input("Qual o seu nome?").strip()
        player = Player(nome)
        print(f"Olá {player} esse é o maravilhoso mundo Pokemon!!")
        print("A partir de agora sua missão é se tornar um MESTRE POKEMON.")
        print("Capture o máximo de pokemons que conseguir e derrote seus inimigos.")
        print("Sua jornada começa agora!!!")
        player.mostrar_dinheiro()

        if player.pokemons:
            print("Já vi que você tem alguns pokemons!!")
            player.mostrar_pokemons()
        else:
            print("Você ainda não tem nenhum pokemon, portanto precisa escolher um deles:")
            escolher_pokemon_inicial(player)

        print("Pronto, agora enfrente seu arqui-inimigo desde a época da infância: Gary")
        gary = Inimigo(nome="Gary", pokemons=[PokemonAgua("Squirtle", level=1)])
        player.batalhar(gary)
        salvar_jogo(player)

    while True:
        print("----------------------------------------")
        print("O que você deseja fazer agora?")
        print("0 - Sair do Pokejogo")
        print("1 - Explorar esse Pokemundo")
        print("2 - Lutar contra um Pokeinimigo")
        print("3 - Ver Pokeagenda")
        escolha = input("Sua escolha: ")

        if escolha == "0":
            print("FIM DE JOGO")
            break
        elif escolha == "1":
            player.explorar()
            salvar_jogo(player)
        elif escolha == "2":
            inimigo_aleatorio = Inimigo()
            player.batalhar(inimigo_aleatorio)
            salvar_jogo(player)
        elif escolha == "3":
            player.mostrar_pokemons()
        else:
            print("Escolha inválida")