# Exemplo do padrão Builder em Python
# Exemplo: Construção de um computador personalizado


# Produto final que será construído
class Computador:
    def __init__(self):
        self.processador = None
        self.memoria = None
        self.armazenamento = None
        self.placa_video = None

    def exibir_configuracao(self):
        print("=== Configuração do Computador ===")
        print(f"Processador: {self.processador}")
        print(f"Memória RAM: {self.memoria}")
        print(f"Armazenamento: {self.armazenamento}")
        print(f"Placa de vídeo: {self.placa_video}")

# Classe Builder
# Define os métodos necessários para construir cada parte do produto
class ComputadorBuilder:
    def __init__(self):
        self.computador = Computador()

    def adicionar_processador(self):
        pass

    def adicionar_memoria(self):
        pass

    def adicionar_armazenamento(self):
        pass

    def adicionar_placa_video(self):
        pass

    def obter_resultado(self):
        return self.computador

# Builder concreto
# Responsável por criar um computador gamer
class ComputadorGamerBuilder(ComputadorBuilder):

    def adicionar_processador(self):
        self.computador.processador = "Intel Core i9"

    def adicionar_memoria(self):
        self.computador.memoria = "32 GB"

    def adicionar_armazenamento(self):
        self.computador.armazenamento = "2 TB SSD"

    def adicionar_placa_video(self):
        self.computador.placa_video = "RTX 5090"
        
# Director
# Controla a ordem em que o objeto será construído
class Diretor:

    def construir_computador(self, builder):
        builder.adicionar_processador()
        builder.adicionar_memoria()
        builder.adicionar_armazenamento()
        builder.adicionar_placa_video()


# Programa principal
if __name__ == "__main__":

    diretor = Diretor()

    # Cria o builder específico
    builder_gamer = ComputadorGamerBuilder()

    # O diretor coordena a construção
    diretor.construir_computador(builder_gamer)

    # Obtém o produto final
    computador = builder_gamer.obter_resultado()

    # Exibe o resultado
    computador.exibir_configuracao()
