import random
from abc import ABC, abstractmethod


class Personagem(ABC):
    def __init__(self, nome, pontos_HP, ataque):
        self._nome = nome
        if pontos_HP < 1:
            print(f"AVISO: HP INVÁLIDO PARA {nome}. HP NÃO PODE SER MENOR QUE 1. HP AJUSTADO PARA 1 ")
            pontos_HP = 1
        self._pontos_HP = pontos_HP
        self._ataque = ataque
        self.inventario = Inventario()
        self.vida_maxima = pontos_HP
        self.habilidades = []
        self.poder_mana = 0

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
        print(f"{self.nome} atacou {inimigo.nome} infligindo {self.ataque} de dano!")
        inimigo.receber_dano(self.ataque)

    def receber_dano(self, dano):
        self._pontos_HP -= dano
        if self._pontos_HP < 0:
            self._pontos_HP = 0
        print(f"{self._nome} agora tem {self._pontos_HP} pontos de vida restantes.\n")

    def esta_vivo(self):
        return self._pontos_HP > 0

    def usar_pocao_do_inventario(self):
        for i, item in enumerate(self.inventario.itens):
            if isinstance(item, Pocao):
                cura = item.cura
                antes = self._pontos_HP
                self._pontos_HP += cura
                if self._pontos_HP > self.vida_maxima:
                    self._pontos_HP = self.vida_maxima
                self.inventario.itens.pop(i)
                print(f"{self.nome} usou {item.nome} e recuperou {self._pontos_HP - antes} ponto(s) de HP. (HP atual: {self._pontos_HP}/{self.vida_maxima})")
                return True
        print(f"{self.nome} não possui poções no inventário.")
        return False

    def adicionar_habilidade(self, habilidade):
        self.habilidades.append(habilidade)
        print(f"Habilidade {habilidade.nome} adicionada a {self.nome}.")

    def usar_habilidade(self, indice, alvo):
        if len(self.habilidades) == 0:
            print(f"{self.nome} não possui habilidades.")
            return False
        if indice < 0 or indice >= len(self.habilidades):
            print("Índice de habilidade inválido.")
            return False
        hab = self.habilidades[indice]
        return hab.usar(self, alvo)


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
        self.tem_arma_especial = False

    def mostrar_informacoes(self):
        print(f"Nome: {self.nome} | Vida: {self.pontos_HP} | Ataque: {self.ataque} | Precisão: {self.precisao}")

    def atacar(self, inimigo):
        chance_base = 0.25
        if self.tem_arma_especial:
            chance_base = 0.50
        chance_real = chance_base * (self.precisao / 10)
        if random.random() < chance_real:
            dano = self.ataque * 2
            print(f"Crítico! {self.nome} acertou um tiro perfeito causando {dano} de dano.")
        else:
            dano = self.ataque
            print(f"{self.nome} atacou {inimigo.nome} causando {dano} de dano.")
        inimigo.receber_dano(dano)


class Inimigo(Personagem):
    def __init__(self, nome, pontos_HP, ataque):
        super().__init__(nome, pontos_HP, ataque)

    def mostrar_informacoes(self):
        print(f"Nome: {self.nome} | Vida: {self.pontos_HP} | Ataque: {self.ataque}")


class Itens(ABC):
    def __init__(self, item):
        self._item = item

    @property
    def nome(self):
        return self._item

    @abstractmethod
    def mostrar_informacoes(self):
        pass


class Arma(Itens):
    def __init__(self, item, poder):
        super().__init__(item)
        self.poder = poder

    def mostrar_informacoes(self):
        print(f"Arma: {self.nome} | Poder: {self.poder}")


class Pocao(Itens):
    def __init__(self, item, cura):
        super().__init__(item)
        self.cura = cura

    def mostrar_informacoes(self):
        print(f"Poção: {self.nome} | Cura: {self.cura}")


def equipar_arma(personagem, arma):
    print(f"{personagem.nome} equipou {arma.nome}! (+{arma.poder} de ataque)")
    personagem._ataque += arma.poder


def usar_pocao(personagem, pocao):
    print(f"{personagem.nome} usou {pocao.nome} e recuperou {pocao.cura} de HP!")
    personagem._pontos_HP += pocao.cura
    if personagem._pontos_HP > personagem.vida_maxima:
        personagem._pontos_HP = personagem.vida_maxima


class Inventario:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):
        self.itens.append(item)
        print(f"Item: {item.nome} adicionado ao inventário.")

    def mostrar_inventario(self):
        if not (self.itens):
            print("Inventário vazio.")
        else:
            print(f"Inventário:")
            for item in self.itens:
                item.mostrar_informacoes()


def criar_goblin_padrao():
    return Inimigo("Goblin", 12, 4)


class Dado:
    def __init__(self, faces=6):
        self.faces = faces

    def rolar(self):
        return random.randint(1, self.faces)


class Habilidade:
    def __init__(self, nome):
        self.nome = nome

    def usar(self, caster, alvo):
        raise NotImplementedError("Essa habilidade deve implementar o método usar.")


class AtaqueForte(Habilidade):
    def __init__(self, multiplicador=1.5):
        super().__init__("AtaqueForte")
        self.multiplicador = multiplicador

    def usar(self, caster, alvo):
        dano = int(caster.ataque * self.multiplicador)
        print(f"{caster.nome} usa Ataque Forte! causa {dano} de dano em {alvo.nome}.")
        alvo.receber_dano(dano)
        return True


class BolaDeFogo(Habilidade):
    def __init__(self, custo_mana=5, dano_base=10):
        super().__init__("BolaDeFogo")
        self.custo_mana = custo_mana
        self.dano_base = dano_base

    def usar(self, caster, alvo):
        try:
            if caster.poder_mana < self.custo_mana:
                print(f"{caster.nome} não tem mana suficiente ({caster.poder_mana}) para usar Bola de Fogo (custo {self.custo_mana}).")
                return False
            caster.poder_mana -= self.custo_mana
            dano = self.dano_base + caster.ataque
            print(f"{caster.nome} lança Bola de Fogo em {alvo.nome} causando {dano} de dano! (Mana restante: {caster.poder_mana})")
            alvo.receber_dano(dano)
            return True
        except AttributeError:
            print(f"{caster.nome} não possui mana para usar Bola de Fogo.")
            return False


class Orc(Inimigo):
    def __init__(self, nome="Orc", pontos_HP=20, ataque=6, chance_critico=0.2):
        super().__init__(nome, pontos_HP, ataque)
        self.chance_critico = chance_critico

    def atacar(self, inimigo):
        if random.random() < self.chance_critico:
            dano = self.ataque * 2
            print(f"{self.nome} acertou um golpe crítico em {inimigo.nome} causando {dano} de dano!")
        else:
            dano = self.ataque
            print(f"{self.nome} atacou {inimigo.nome} causando {dano} de dano.")
        inimigo.receber_dano(dano)


def aplicar_variacao_dano(dano_base, dado):
    roll = dado.rolar()
    media = (dado.faces + 1) / 2
    variacao = int(roll - media)
    dano_final = dano_base + variacao
    if dano_final < 0:
        dano_final = 0
    return dano_final, roll


class Batalha:
    def __init__(self, combatente_a, combatente_b, dado=None):
        self.a = combatente_a
        self.b = combatente_b
        self.dado = dado if dado is not None else Dado(6)

    def _equipe_viva(self, equipe):
        for m in equipe:
            if m.esta_vivo():
                return True
        return False

    def _escolher_alvo(self, atacante, oponente):
        if isinstance(oponente, list):
            vivos = [m for m in oponente if m.esta_vivo()]
            if len(vivos) == 0:
                return None
            return random.choice(vivos)
        else:
            if oponente.esta_vivo():
                return oponente
            return None

    def _realizar_ataque(self, atacante, alvo):
        if (not atacante.esta_vivo()) or (alvo is None) or (not alvo.esta_vivo()):
            return
        if len(atacante.habilidades) > 0 and random.random() < 0.3:
            indice = random.randint(0, len(atacante.habilidades) - 1)
            print(f"{atacante.nome} tenta usar habilidade {atacante.habilidades[indice].nome} em {alvo.nome}.")
            atacante.usar_habilidade(indice, alvo)
        else:
            dano_base = atacante.ataque
            dano, roll = aplicar_variacao_dano(dano_base, self.dado)
            print(f"{atacante.nome} ataca {alvo.nome} (dano base {dano_base}, rolagem {roll}) causando {dano} de dano.")
            alvo.receber_dano(dano)

    def lutar(self, pausa_por_turno=False):
        if not isinstance(self.a, list) and not isinstance(self.b, list):
            atacante_vez = random.choice([self.a, self.b])
            print(f"BATALHA 1x1: {self.a.nome} VS {self.b.nome}")
            while self.a.esta_vivo() and self.b.esta_vivo():
                if atacante_vez == self.a:
                    self._realizar_ataque(self.a, self.b)
                else:
                    self._realizar_ataque(self.b, self.a)
                atacante_vez = self.b if atacante_vez == self.a else self.a
                if pausa_por_turno:
                    input("Pressione ENTER para o próximo turno...\n")
            vencedor = self.a if self.a.esta_vivo() else self.b
            print(f"Vencedor: {vencedor.nome}")
            return vencedor

        equipe_a = self.a if isinstance(self.a, list) else [self.a]
        equipe_b = self.b if isinstance(self.b, list) else [self.b]
        turno = 0
        print(f"BATALHA EM EQUIPES: A ({len(equipe_a)}) VS B ({len(equipe_b)})")
        while self._equipe_viva(equipe_a) and self._equipe_viva(equipe_b):
            turno += 1
            print(f"\n--- TURNO {turno} ---")
            for membro in equipe_a:
                if membro.esta_vivo():
                    alvo = self._escolher_alvo(membro, equipe_b)
                    if alvo:
                        self._realizar_ataque(membro, alvo)
            if not self._equipe_viva(equipe_b):
                break
            for membro in equipe_b:
                if membro.esta_vivo():
                    alvo = self._escolher_alvo(membro, equipe_a)
                    if alvo:
                        self._realizar_ataque(membro, alvo)
            if pausa_por_turno:
                input("Pressione ENTER para o próximo turno...\n")
        vencedor = "Equipe A" if self._equipe_viva(equipe_a) else "Equipe B"
        print(f"\nVencedor da batalha em equipe: {vencedor}")
        return vencedor


guerreiro = Guerreiro("Thor", 20, 5)
mago = Mago("Merlin", 15, 7, 12)
arqueiro = Arqueiro("Legolas", 18, 6, 9)
goblin = Inimigo("Goblin", 12, 4)

espada_longa = Arma("Espada Longa", 4)
cajado_magico = Arma("Cajado Mágico", 6)
flexa_flamejante = Arma("Flexa Flamejante", 9)
pocao_vida = Pocao("Poção de Vida", 10)

guerreiro.adicionar_habilidade(AtaqueForte(2.0))
mago.adicionar_habilidade(BolaDeFogo(custo_mana=5, dano_base=12))
arqueiro.adicionar_habilidade(AtaqueForte(1.8))

print("HEROÍS")
guerreiro.mostrar_informacoes()
mago.mostrar_informacoes()
arqueiro.mostrar_informacoes()

print("\nINIMIGO")
goblin.mostrar_informacoes()

print("\nQual personagem irá agir?")
print("1 - Thor o Guerreiro\n2 - Merlin o Mago\n3 - Legolas o Arqueiro")
escolha = int(input("Escolha: "))

match escolha:
    case 1:
        heroi = guerreiro
    case 2:
        heroi = mago
    case 3:
        heroi = arqueiro
    case _:
        print("Escolha inválida! Usando Thor por padrão.")
        heroi = guerreiro

print(f"\nBATALHA INICIADA: {heroi.nome} VS {goblin.nome}!\n")

while heroi.esta_vivo() and goblin.esta_vivo():
    atacante = random.choice([heroi, goblin])

    if atacante == heroi:
        heroi.atacar(goblin)
    else:
        goblin.atacar(heroi)

    input("Pressione ENTER para o próximo turno...\n")

print("======= RESULTADO FINAL =======")

if heroi.esta_vivo():
    print(f"{heroi.nome} venceu a batalha e encontrou itens!\n")

    heroi.inventario.adicionar_item(pocao_vida)

    if isinstance(heroi, Guerreiro):
        heroi.inventario.adicionar_item(espada_longa)
    if isinstance(heroi, Mago):
        heroi.inventario.adicionar_item(cajado_magico)
    if isinstance(heroi, Arqueiro):
        heroi.inventario.adicionar_item(flexa_flamejante)

    if isinstance(heroi, Guerreiro):
        equipar_arma(heroi, espada_longa)
    elif isinstance(heroi, Mago):
        equipar_arma(heroi, cajado_magico)
    elif isinstance(heroi, Arqueiro):
        equipar_arma(heroi, flexa_flamejante)
        heroi.tem_arma_especial = True

    heroi.usar_pocao_do_inventario()

    print(f"\nSTATUS APÓS VITÓRIA:")
    heroi.mostrar_informacoes()

    print(f"\nINVENTÁRIO DO HÉROI:")
    heroi.inventario.mostrar_inventario()

else:
    print(f"{goblin.nome} venceu a batalha!")


print("\n================ TESTES DE FUNCIONALIDADES EXTRAS ================\n")

goblin_padrao = criar_goblin_padrao()
print("Goblin padrão criado:")
goblin_padrao.mostrar_informacoes()

d6 = Dado(6)
print(f"\nRolando um dado de 6 lados: {d6.rolar()}")

orc = Orc()
print("\nOrc criado:")
orc.mostrar_informacoes()

print("\nGuerreiro usando habilidade Ataque Forte contra Goblin Padrão:")
guerreiro.usar_habilidade(0, goblin_padrao)

print("\n=========== BATALHA GERENCIADA (1x1) ===========")
batalha1 = Batalha(guerreiro, orc)
batalha1.lutar()

print("\n=========== BATALHA EM EQUIPE ===========")
equipe_herois = [Guerreiro("Thor", 22, 6), Mago("Merlin", 15, 7, 9)]
equipe_inimigos = [Orc(), criar_goblin_padrao()]

batalha2 = Batalha(equipe_herois, equipe_inimigos)
batalha2.lutar()

print("\n================= FIM DOS TESTES =================")
