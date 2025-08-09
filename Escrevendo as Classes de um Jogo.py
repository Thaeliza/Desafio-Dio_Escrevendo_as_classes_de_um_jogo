#Escrevendo as Classes de um Jogo

class Jogador:

    def __init__(self, nome, idade, tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo    

    def apresentar_jogador(self):       
        print (f"Oi, meu nome é {self.nome}, tenho {self.idade} anos de idade e sou um(a) {self.tipo}. Seja bem-vindo(a) ao jogo!")

    def atacar (self):
        if self.tipo == "Guerreiro":
            ataque = "espada"
        elif self.tipo == "Mago":
            ataque = "magia"
        elif self.tipo == "Arqueiro":
            ataque = "arco e flecha"
        elif self.tipo == "monge":
            ataque = "artes marciais"
        elif self.tipo == "ninja":
            ataque = "shuriken"
        elif self.tipo == "anao":
            ataque = "machado"
        elif self.tipo == "elfo":
            ataque = "arco e flecha"
        elif self.tipo == "assassino":
            ataque = "adaga"
        else:   
            ataque = "punhos"

        print(f"O {self.nome} atacou usando {ataque}!")   

jogador_guerreiro = Jogador ("Hércules", 50, "Guerreiro")       
jogador_mago = Jogador ("Merlinda", 100, "Mago")
jogador_arqueiro = Jogador ("Robinho Hood", 30, "Arqueiro")
jogador_monge = Jogador ("Dalai", 89, "monge")
jogador_ninja = Jogador ("Charuto", 20, "ninja")
jogador_anao = Jogador ("Gimli", 200, "anao")
jogador_elfo = Jogador ("Arwen", 150, "elfo")
jogador_assassino = Jogador ("Serius", 35, "assassino")


jogador_guerreiro.apresentar_jogador()
jogador_guerreiro.atacar()

jogador_mago.apresentar_jogador()
jogador_mago.atacar()

jogador_arqueiro.apresentar_jogador()
jogador_arqueiro.atacar()

jogador_monge.apresentar_jogador()
jogador_monge.atacar()

jogador_ninja.apresentar_jogador()
jogador_ninja.atacar()

jogador_anao.apresentar_jogador()
jogador_anao.atacar()

jogador_elfo.apresentar_jogador()
jogador_elfo.atacar()

jogador_assassino.apresentar_jogador()  
jogador_assassino.atacar()







    