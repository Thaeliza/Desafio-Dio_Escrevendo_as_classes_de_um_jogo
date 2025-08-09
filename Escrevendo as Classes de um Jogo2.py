#Escrevendo as Classes de um Jogo

class Jogador:

    def __init__(self, nome, idade, tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo    

    def apresentar_jogador(self):       
        print (f"Oi, meu nome é {self.nome}, tenho {self.idade} anos de idade e sou um(a) {self.tipo}. Estou pronto(a) para o combate!")

    def atacar (self):
        if self.tipo == "Guerreiro":
            ataque = "espada"
        elif self.tipo == "Mago":
            ataque = "magia"
        elif self.tipo == "Arqueiro":
            ataque = "arco e flecha"
        elif self.tipo == "Monge":
            ataque = "artes marciais"
        elif self.tipo == "Ninja":
            ataque = "shuriken"
        elif self.tipo == "Anao":
            ataque = "machado"
        elif self.tipo == "Elfo":
            ataque = "arco e flecha"
        elif self.tipo == "Assassino":
            ataque = "adaga"
        else:
            ataque = "ataque desconhecido"

        print(f"{self.nome} atacou usando {ataque}!")   


input_nome = input("Digite o nome do jogador: ")
input_idade = int(input("Digite a idade do jogador: "))
input_tipo = input("Digite o tipo do jogador (Guerreiro, Mago, Arqueiro, Monge, Ninja, Anao, Elfo, Assassino): ").lower().capitalize()  

jogador_escolhido = Jogador(input_nome, input_idade, input_tipo)
jogador_escolhido.apresentar_jogador()
jogador_escolhido.atacar()


