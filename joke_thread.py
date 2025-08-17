import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QStatusBar
from PyQt5.QtCore import QThread, pyqtSignal, Qt
from PyQt5.QtGui import QFont, QColor


# --- Classe para a Thread de Trabalho ---
# Esta classe de worker é essencial para manter a UI responsiva.
# Ela executa a chamada da API em uma thread separada para não bloquear
# a thread principal da interface gráfica.
class JokeWorker(QThread):
    # Sinal para comunicação assíncrona. Agora emite uma tupla (setup, delivery)
    # Para piadas de uma parte, delivery será uma string vazia.
    joke_fetched = pyqtSignal(str, str)  # Emite setup_text, delivery_text
    error = pyqtSignal(str)

    def __init__(self, api_url):
        super().__init__()
        self.api_url = api_url

    def run(self):
        """Método principal da thread. Faz a requisição HTTP."""
        try:
            response = requests.get(self.api_url, timeout=10)
            response.raise_for_status()
            data = response.json()

            if 'setup' in data and 'punchline' in data:
                setup_text = data['setup']
                delivery_text = data['punchline']
                self.joke_fetched.emit(setup_text, delivery_text)
            else:
                self.error.emit("A resposta da API não contém informações de tipo de piada.")

        except requests.exceptions.RequestException as e:
            self.error.emit(f"Erro de conexão com a API: {e}")
        except Exception as e:
            self.error.emit(f"Ocorreu um erro inesperado: {e}")


# --- Classe da Janela Principal da Aplicação ---
class JokeApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Piada do Dia (PyQt + API)")
        self.setGeometry(100, 100, 900, 300)  # Aumentado um pouco a altura para as duas labels

        self.api_url = "https://eloquent-sprite-818b50.netlify.app/.netlify/functions/api/random_joke"

        self.initUI()

    def initUI(self):
        """Inicializa e configura os widgets da interface gráfica."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        layout.setSpacing(15)  # Espaçamento entre as labels e o botão

        # Rótulo para exibir o "Setup" da piada
        self.setup_label = QLabel("Clique no botão para buscar uma piada!")
        self.setup_label.setFont(QFont("Arial", 14, QFont.Bold))  # Fonte maior e em negrito para o setup
        self.setup_label.setWordWrap(True)
        self.setup_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.setup_label)

        # Rótulo para exibir a "Resposta" da piada
        self.delivery_label = QLabel("")  # Começa vazio
        self.delivery_label.setFont(QFont("Arial", 12))  # Fonte menor para a resposta
        self.delivery_label.setWordWrap(True)
        self.delivery_label.setAlignment(Qt.AlignCenter)
        self.delivery_label.setStyleSheet("color: #555555;")  # Cor mais escura para a resposta
        layout.addWidget(self.delivery_label)

        # Adiciona um "stretch" para empurrar o botão para baixo e dar mais espaço às piadas
        layout.addStretch(1)

        # Botão para buscar uma nova piada
        self.fetch_button = QPushButton("Buscar Nova Piada")
        self.fetch_button.clicked.connect(self.fetch_joke)
        self.fetch_button.setFixedSize(220, 45)  # Tamanho um pouco maior para o botão

        # Adiciona o botão a um layout vertical para centralizá-lo horizontalmente
        button_layout = QVBoxLayout()
        button_layout.addWidget(self.fetch_button, alignment=Qt.AlignCenter)
        layout.addLayout(button_layout)

        central_widget.setLayout(layout)

        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)

    def fetch_joke(self):
        """Inicia a busca pela piada na thread de trabalho."""
        self.setup_label.setText("Buscando piada...")
        self.delivery_label.setText("")  # Limpa a resposta ao buscar nova piada
        self.statusBar.showMessage("Conectando à API...")
        self.fetch_button.setEnabled(False)

        self.thread = JokeWorker(self.api_url)
        self.thread.joke_fetched.connect(self.display_joke)
        self.thread.error.connect(self.display_error)
        self.thread.finished.connect(self.on_thread_finished)
        self.thread.start()

    def display_joke(self, setup, delivery):
        """Slot chamado quando a piada é buscada com sucesso."""
        self.setup_label.setText(setup)
        self.delivery_label.setText(delivery)  # Exibe a resposta
        self.statusBar.showMessage("Piada carregada!", 5000)

    def display_error(self, message):
        """Slot chamado em caso de erro na busca."""
        self.setup_label.setText("Falha ao carregar a piada.")
        self.delivery_label.setText("")  # Garante que a resposta também seja limpa em caso de erro
        self.statusBar.showMessage(message)

    def on_thread_finished(self):
        """Slot chamado quando a thread termina sua execução."""
        self.fetch_button.setEnabled(True)


# --- Ponto de entrada da aplicação ---
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = JokeApp()
    window.show()
    sys.exit(app.exec_())
