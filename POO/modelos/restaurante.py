class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._cardapio = []
        self._avaliacoes = []
        self._ativo = True
        Restaurante.restaurantes.append(self)

    def __str__(self):
        status = "Aberto" if self._ativo else "Fechado"
        return f'{self._nome} | {self._categoria} | {status}'

    @property
    def nome(self):
        return self._nome

    @property
    def ativo(self):
        return self._ativo

    @property
    def media_avaliacao(self):
        if not self._avaliacoes:
            return "Sem avaliações"
        media = sum(av._nota for av in self._avaliacoes) / len(self._avaliacoes)
        return f"{media:.1f}"

    def alternar_estado(self):
        self._ativo = not self._ativo

    def adicionar_item_cardapio(self, item):
        self._cardapio.append(item)

    def adicionar_avaliacao(self, avaliacao):
        self._avaliacoes.append(avaliacao)

    def exibir_cardapio(self):
        if not self._cardapio:
            print("Cardápio vazio.")
            return
        print(f"\nCardápio de {self._nome}")
        print("-" * 40)
        for item in self._cardapio:
            print(item)
        print("-" * 40)

    @classmethod
    def listar_restaurantes(cls):
        if not cls.restaurantes:
            print("Nenhum restaurante cadastrado.")
            return
        print(f"{'Nome do Restaurante'.ljust(25)} | {'Categoria'.ljust(15)} | {'Status'.ljust(10)} | {'Avaliação'.ljust(10)}")
        print("-" * 70)
        for restaurante in cls.restaurantes:
            status = "Aberto" if restaurante._ativo else "Fechado"
            print(f'{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(15)} | {status.ljust(10)} | {restaurante.media_avaliacao}')

    @classmethod
    def buscar_por_nome(cls, nome):
        for restaurante in cls.restaurantes:
            if restaurante._nome.lower() == nome.lower():
                return restaurante
        return None