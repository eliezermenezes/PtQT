import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class PiadaApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Piada do Dia (PyQt)")
        self.setGeometry(100, 100, 800, 350)

        self.piada_url = "https://eloquent-sprite-818b50.netlify.app/.netlify/functions/api/random_joke"

        self.iniciar_app()

    def iniciar_app(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        layout.setSpacing(15)

        # Rótulo para exibir o nome da piada
        self.setup_label = QLabel("Clique no botão para buscar uma piada!")
        self.setup_label.setFont(QFont("Arial", 16, QFont.Bold))
        self.setup_label.setWordWrap(True)
        self.setup_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.setup_label)

        # Rótulo para exibir a resposta da piada
        self.delivery_label = QLabel("")
        self.delivery_label.setFont(QFont("Arial", 12))
        self.delivery_label.setWordWrap(True)
        self.delivery_label.setAlignment(Qt.AlignCenter)
        self.delivery_label.setStyleSheet("color: #555555;")
        layout.addWidget(self.delivery_label)

        # Adiciona um "stretch" para empurrar o botão para baixo e dar mais espaço às piadas
        layout.addStretch(1)

        # Botão para buscar uma nova piada
        self.fetch_button = QPushButton("Buscar nova piada")
        self.fetch_button.clicked.connect(self.buscar_piada)
        self.fetch_button.setFixedSize(220, 45)

        # Adiciona o botão a um layout vertical para centralizá-lo horizontalmente
        button_layout = QVBoxLayout()
        button_layout.addWidget(self.fetch_button, alignment=Qt.AlignCenter)
        layout.addLayout(button_layout)

        central_widget.setLayout(layout)

    def buscar_piada(self):
        try:
            response = requests.get(self.piada_url, timeout=10)
            data = response.json()
            self.setup_label.setText(data['setup'])
            self.delivery_label.setText(data['punchline'])
        except Exception:
            self.setup_label.setText("Falha ao carregar a piada.")
            self.delivery_label.setText("")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PiadaApp()
    window.show()
    sys.exit(app.exec_())
