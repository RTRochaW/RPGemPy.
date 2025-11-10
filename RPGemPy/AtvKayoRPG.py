from abc import ABC, abstractmethod

class Personagem(ABC):
    def __init__(self, nome, pontos_HP, ataque):
        self._nome = nome
        self._pontos_HP = pontos_HP
        self._ataque = ataque

    @property
    def nome(self):
        return self._nome

    @property
    def pontos_HP(self):
        return self._pontos_HP

    @property
    def ataque(self):
        return self._ataque

    @abstractmethod
    def mostrar_informacoes(self):
        pass

    def atacar(self, inimigo):
        print(f"{self.nome} atacou {inimigo.nome} Infligindo {self.ataque} de dano")
        inimigo.receber_dano(self.ataque)


class Guerreiro(Personagem):
    def __init__(self, nome, pontos_HP, ataque):
        super().__init__(nome, pontos_HP, ataque)

    def mostrar_informacoes(self):
        print(f"Nome: {self.nome} | Vida: {self.pontos_HP} | Ataque: {self.ataque}")


class Mago(Personagem):
    def __init__(self, nome, pontos_HP, ataque, poder_mana):
        super().__init__(nome, pontos_HP, ataque)
        self.poder_mana = poder_mana

    def mostrar_informacoes(self):
        print(f"Nome: {self.nome} | Vida: {self.pontos_HP} | Ataque: {self.ataque} | Mana: {self.poder_mana}")


class Arqueiro(Personagem):
    def __init__(self, nome, pontos_HP, ataque, precisao):
        super().__init__(nome, pontos_HP, ataque)
        self.precisao = precisao

    def mostrar_informacoes(self):
        print(f"Nome: {self.nome} | Vida: {self.pontos_HP} | Ataque: {self.ataque} | Precisão: {self.precisao}")


class Inimigos(ABC):
    def __init__(self, nome, pontos_HP, ataque):
        self._nome = nome
        self._pontos_HP = pontos_HP
        self._ataque = ataque

    @property
    def nome(self):
        return self._nome

    @property
    def pontos_HP(self):
        return self._pontos_HP

    @property
    def ataque(self):
        return self._ataque

    def receber_dano(self, dano):
        self._pontos_HP -= dano
        if self._pontos_HP < 0:
            self._pontos_HP = 0
        print(f"{self._nome} agora tem {self._pontos_HP} pontos de vida restantes.\n")

    def mostrar_informacoes(self):
        print(f"Nome: {self.nome} | Vida: {self.pontos_HP} | Ataque: {self.ataque}")


class Goblin(Inimigos):
    def __init__(self, nome, pontos_HP, ataque):
        super().__init__(nome, pontos_HP, ataque)


guerreiro = Guerreiro("Conan", 20, 5)
mago = Mago("Gandalf", 15, 7, 12)
arqueiro = Arqueiro("Legolas", 18, 6, 9)
goblin = Goblin("Goblin", 12, 4)

print("HEROÍS")
guerreiro.mostrar_informacoes()
mago.mostrar_informacoes()
arqueiro.mostrar_informacoes()
print("\nINIMIGOS:")
goblin.mostrar_informacoes()


print("\nQual personagem irá agir?")
print("1 - Conan o guerreiro\n2 - Gandalf o mago\n3 - Legolas o arqueiro")
escolha = int(input("Escolha: "))

match escolha:
    case 1:
        guerreiro.atacar(goblin)
    case 2:
        mago.atacar(goblin)
    case 3:
        arqueiro.atacar(goblin)
    case _:
        print("Escolha um heroí para atacar o inimigo")


print("INIMIGOS APOS O TURNO:")
goblin.mostrar_informacoes()
