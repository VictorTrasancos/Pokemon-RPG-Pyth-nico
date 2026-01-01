import random
from pokemon_game import * # * Importa o arquivo completo

NOMES = ["Thiago","Marina","Ricardo","Isabela","Gustavo",
        "Bianca","Felipe","Camila","Victor","Leticia","Leonardo",
        "Sofia","Diego","Valentina","Hugo"]
POKEMONS = [
    PokemonFogo('Charmander'),
    PokemonFogo('Flarion'),
    PokemonFogo('Charmilion'),
    PokemonEletrico('Pikachu'),
    PokemonEletrico('Raichu'),
    PokemonAgua('Squirtle'),
    PokemonAgua('Margicap'),
]

class Pessoa:

    def __init__(self, nome=None, pokemons=[],dinheiro=100):
        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)

        self.pokemons = pokemons

        self.dinheiro = dinheiro


    def __str__(self):
        return self.nome
    

    def mostrar_pokemons(self):

        if self.pokemons:
            print(f'Pokemons de {self}:')
            for index, pokemon in enumerate(self.pokemons):
                print(f"{index} - {pokemon}")
        else:
            print(f'{self} não possui pokemons')


    def escolher_pokemon(self):
        if self.pokemons:
            pokemon_escolhido = random.choice(self.pokemons)
            print(f'{self} escolheu {pokemon_escolhido}')
            return pokemon_escolhido
        else:
            print("Esse jogador não possui NENHUM pokemon para ser escolhido!!")
            return None

    
    def mostrar_dinheiro(self):
        print(f'Você possui R${self.dinheiro}')


    def ganhar_dinheiro(self,quantidade):
        self.dinheiro += quantidade
        print(f'Você ganhou R${quantidade}')
        self.mostrar_dinheiro()

    def batalhar(self, pessoa):
        print(f'{self} iniciou uma batalha com {pessoa}')
        pessoa.mostrar_pokemons()
        pokemon_inimigo = pessoa.escolher_pokemon()

        pokemon = self.escolher_pokemon()

        if pokemon and pokemon_inimigo:
            while True:
                vitoria = pokemon.atacar(pokemon_inimigo)
                if vitoria:
                    print(f'{self} ganhou a batalha')
                    self.ganhar_dinheiro(pokemon_inimigo.level * 100)
                    break
                vitoria_inimiga = pokemon_inimigo.atacar(pokemon)

                if vitoria_inimiga:
                    print(f'{pessoa} ganhou a batalha')
                    break

                if pokemon.vida <= 0:
                    print(f'{self} perdeu a batalha!!')
                elif pokemon_inimigo.vida <= 0:
                    print(f'{pessoa} perdeu a batalha!!')
        else:
            print("Essa batalha não pode ocorrer")


class Player(Pessoa):
    tipo = 'Player'

    def capturar(self, pokemon):
        self.pokemons.append(pokemon)
        print(f'{self} capturou {pokemon}')
    

    def escolher_pokemon(self):
        self.mostrar_pokemons()

        if self.pokemons:
            while True:
                escolha = input("Escolha o seu Pokemon:")
                try:
                    escolha = int(escolha)
                    pokemon_escolhido = self.pokemons[escolha]
                    print(f">>>>> {pokemon_escolhido} eu escolho você <<<<<")
                    return pokemon_escolhido
                except:
                    print("Escolha inválida!!")
        else:
            print("Esse jogador não possui NENHUM pokemon para ser escolhido!!")


    def explorar(self):
        if random.random() <= 0.3:
            pokemon = random.choice(POKEMONS)
            print(f'Você encontrou um Pokemon Selvagem: {pokemon}')
            
            escolha = input("Deseja capturar esse pokemon? (S/N): ")
            if escolha == "S" or escolha == "s":
                if random.random() >= 0.5:
                    self.capturar(pokemon)
                else:
                    print("OPS, o pokemon fugiu!!!")
            else:
                print("Entendido, boa viagem!!")
        else:
            print("Essa exploração não foi efetiva")



class Inimigo(Pessoa):
    tipo = 'Inimigo'

    def __init__(self, nome=None, pokemons=None):

        if not pokemons:
            pokemons_aleatorio = []
            for i in range(random.randint(1,6)):
                pokemons_aleatorio.append(random.choice(POKEMONS))

            super().__init__(nome=nome, pokemons=pokemons_aleatorio) # Super acessa a classe pai

        else:
            super().__init__(nome=nome, pokemons=pokemons)   

    



