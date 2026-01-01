# Pokemon RPG Pythônico

Um jogo de RPG baseado em classes para demonstrar conceitos de **Programação Orientada a Objetos (POO)**

## Funcionalidades

* **Escolha Inicial**: O jogador pode começar sua jornada escolhendo um dos pokemons disponíveis
* **Sistema de Captura**: Explore o mapa para encontrar e capturar pokemons selvagens aleatórios com base em probabilidades aleatórias.
* **Batalhas em Turnos**: Sistema de combate entre o jogador e rival, com cálculo de dano baseado no nível e HP.
* **Economia**: Ganhe dinheiro ao vencer batalhas para acumular riqueza em sua jornada.
* **Persistência de Dados**: O jogo utiliza a biblioteca `pickle` para salvar e carregar o progresso do jogador em um arquivo chamado `database.db`.

##  Estrutura do Projeto

O código está organizado em três partes principais:

1.  **`pokemon_game.py`**: Define a lógica base dos pokemons, incluindo os tipos Fogo, Água e Elétrico.
2.  **`pessoa.py`**: Contém as classes para os personagens, diferenciando o comportamento entre o `Player` (usuário) e o `Inimigo` .
3.  **`main.py`**: Gerencia o fluxo principal do jogo, desde a criação do personagem até o menu de exploração.

##  Conceitos de POO Aplicados

* **Herança**: Utilizada para criar tipos específicos de Pokémons (ex: `PokemonFogo`) a partir de uma classe base e para derivar `Player` de `Pessoa`.
* **Polimorfismo**: O método `atacar()` é sobrescrito em cada tipo de pokemon para exibir mensagens de ataque temáticas.
* **Encapsulamento**: Atributos como nome, nível, ataque e vida são organizados dentro das instâncias dos objetos.

## Como Jogar

1.  Certifique-se de ter o Python instalado.
2.  Mantenha os arquivos `main.py`, `pessoa.py` e `pokemon_game.py` no mesmo diretório.
3.  Execute o jogo pelo terminal:
    ```bash
    python main.py
    ```
4.  Siga as instruções na tela para explorar, batalhar ou ver sua Pokeagenda.

##  Salvamento
O progresso é salvo automaticamente após capturas, explorações e batalhas. Para resetar o jogo, basta excluir o arquivo `database.db`.
