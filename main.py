import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QVBoxLayout, QWidget, QLabel, QSpacerItem, QPushButton


class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.nome = QLabel()
        self.nome.setText('Nome')

        self.campo = QLineEdit()

        self.botao = QPushButton('Adicionar na lista')
        self.botao.clicked.connect(self.clique_botao)

        self.lista = QtWidgets.QListWidget()

        espaco = QSpacerItem(0, 0, QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Expanding)

        layout = QVBoxLayout()
        layout.addWidget(self.nome)
        layout.addWidget(self.campo)
        layout.addWidget(self.botao)
        layout.addWidget(self.lista)
        layout.addItem(espaco)

        self.componentes = QWidget()
        self.componentes.setLayout(layout)

        self.setCentralWidget(self.componentes)

        self.setWindowTitle("Aplicação PyQt")
        self.setGeometry(100, 100, 600, 400)

    def clique_botao(self):
        nome = self.campo.text()
        self.adicionar_nome(nome)

    def adicionar_nome(self, nome=None):
        if nome:
            self.lista.addItem(nome)
            self.campo.setText('')


app = QApplication(sys.argv)
window = JanelaPrincipal()
window.show()
sys.exit(app.exec_())
