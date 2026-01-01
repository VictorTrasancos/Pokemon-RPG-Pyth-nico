import random


class Pokemon:
    #Objeto é a instância da classe, tornar aquela classe realidade
    #O método é uma função que está dentro de uma classe
    def __init__(self, especie,level=None, nome=None): #Método construtor - Posso construir meu Pokemon
        #Significa que o tipo utilizado será aquele que for passado como parâmetro da função
        self.especie = especie

        if level:
            self.level = level
        else:
            self.level = random.randint(1,100)

        if nome:
            self.nome = nome
        else:
            self.nome = especie


        self.ataque = self.level * 5
        self.vida = self.level * 10

    def __str__(self): #Str sempre retorna uma string
        return (f"{self.nome}({self.level})")
    
    def atacar(self,pokemon):
        ataque_efetivo = int(self.ataque * random.random() * 1.3) 
        pokemon.vida -= ataque_efetivo    
        print(f'{pokemon} perdeu {ataque_efetivo} pontos de vida')


        if pokemon.vida <= 0:
            print(f'{pokemon} foi derrotado!!')
            return True
        else:
            return False

"""Herança é um conceito onde uma classe filha 
herda atributos e métodos de uma classe pai 
permitindo reutilização de código, organização hierárquica 
e especialização de funcionalidades"""

class PokemonEletrico(Pokemon):
    tipo = 'Eletrico'
    def atacar(self, pokemon):
        print(f'{self} lançou um raio de trovão em direção a {pokemon}')
        return super().atacar(pokemon)


class PokemonFogo(Pokemon):
    tipo = 'Fogo'
    def atacar(self, pokemon):
        print(f'{self} lançou uma bola de fogo em direção a {pokemon}')
        return super().atacar(pokemon)

class PokemonAgua(Pokemon):
    tipo = 'Agua'
    def atacar(self, pokemon):
        print(f'{self} lançou um jato de água em direção a {pokemon}')
        return super().atacar(pokemon)





