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
