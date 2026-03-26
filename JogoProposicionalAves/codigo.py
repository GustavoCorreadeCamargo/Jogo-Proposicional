import sys
from PySide6.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, QStackedWidget, QGridLayout, QHBoxLayout, QFrame, QGraphicsOpacityEffect)
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtCore import Qt, QSize

#Tela do jogo:
class TelaJogo(QWidget):
    def __init__(self, funcao_voltar):
        super().__init__()
        self.funcao_voltar = funcao_voltar
        self.layout_geral = QHBoxLayout(self)
        
        #Lado esquerdo: Aves
        self.container_esquerda = QWidget()
        self.layout_esq = QVBoxLayout(self.container_esquerda)
        self.layout_esq.addStretch()

        titulo_grade = QLabel("SUAS OPÇÕES:")
        titulo_grade.setStyleSheet("font-size: 30px; font-weight: bold; color: #f1c40f; margin-bottom: 20px;")
        self.layout_esq.addWidget(titulo_grade, alignment=Qt.AlignCenter)

        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        self.grid_layout.setSpacing(15)
        
        self.aves_disponiveis = [
            "aguia", "beijaflor", "coruja", "falcao", 
            "flamingo", "ganso", "galo", "garca",
            "papagaio", "pardal", "pelicano", "pato", 
            "pinguim", "urubu", "pombo", "tucano"
        ]

        # Labels
        self.dict_labels = {}

        for i, nome_arq in enumerate(self.aves_disponiveis):
            label_img = QLabel()
            label_img.setFixedSize(140, 140)
            pixmap = QIcon(f"imagens/{nome_arq}.png").pixmap(130, 130)
            label_img.setPixmap(pixmap)
            # Fundo branco
            label_img.setStyleSheet("background-color: white; border-radius: 10px; border: 2px solid #7f8c8d;")
            label_img.setAlignment(Qt.AlignCenter)
            
            row, col = divmod(i, 4)
            self.grid_layout.addWidget(label_img, row, col)
            self.dict_labels[nome_arq] = label_img # Guarda a referência

        self.layout_esq.addWidget(self.grid_widget, alignment=Qt.AlignCenter)
        self.layout_esq.addStretch()
        self.layout_geral.addWidget(self.container_esquerda)

        # Divisória
        linha = QFrame()
        linha.setFrameShape(QFrame.VLine)
        linha.setStyleSheet("color: white;")
        self.layout_geral.addWidget(linha)

        self.container_direita = QWidget()
        self.layout_dir = QVBoxLayout(self.container_direita)
        self.layout_dir.setAlignment(Qt.AlignCenter)

        self.label_status = QLabel("ESCOLHA UMA AVE MENTALMENTE\nE VEJA A LÓGICA AGIR.")
        self.label_status.setStyleSheet("font-size: 35px; color: white; font-weight: bold;")
        self.label_status.setAlignment(Qt.AlignCenter)
        self.layout_dir.addWidget(self.label_status)

        self.btn_pronto = QPushButton("JÁ ESCOLHI! PODE COMEÇAR")
        self.btn_pronto.setFixedSize(400, 100)
        self.btn_pronto.setStyleSheet("font-size: 20px; background-color: #2ecc71; color: white; font-weight: bold; border-radius: 15px;")
        self.btn_pronto.clicked.connect(self.iniciar_logica)
        self.layout_dir.addWidget(self.btn_pronto, alignment=Qt.AlignCenter)

        # Campo de Perguntas
        self.area_perguntas = QWidget()
        layout_sn = QVBoxLayout(self.area_perguntas)
        self.label_pergunta = QLabel("")
        self.label_pergunta.setStyleSheet("font-size: 35px; color: #f1c40f; font-weight: bold;")
        self.label_pergunta.setAlignment(Qt.AlignCenter)
        layout_sn.addWidget(self.label_pergunta)

        botoes_hbox = QHBoxLayout()
        self.btn_sim = QPushButton("SIM")
        self.btn_nao = QPushButton("NÃO")
        for b in [self.btn_sim, self.btn_nao]:
            b.setFixedSize(200, 80)
            b.setStyleSheet("font-size: 22px; font-weight: bold; background-color: white; border-radius: 10px; color: black;")
            botoes_hbox.addWidget(b)
        
        layout_sn.addLayout(botoes_hbox)
        self.layout_dir.addWidget(self.area_perguntas)
        self.area_perguntas.hide()

        self.btn_voltar = QPushButton("VOLTAR AO MENU")
        self.btn_voltar.setFixedSize(200, 40)
        self.btn_voltar.setStyleSheet("background-color: #e74c3c; color: white; margin-top: 50px; font-weight: bold;")
        self.btn_voltar.clicked.connect(self.funcao_voltar)
        self.layout_dir.addWidget(self.btn_voltar, alignment=Qt.AlignCenter)

        self.layout_geral.addWidget(self.container_direita)
        
        self.candidatos = []
        self.fase = 0
        self.btn_sim.clicked.connect(lambda: self.processar_resposta(True))
        self.btn_nao.clicked.connect(lambda: self.processar_resposta(False))

    def atualizar_visual_eliminadas(self):
        #Escurecer pássaros eliminados
        for nome, label in self.dict_labels.items():
            if nome not in self.candidatos:
                # fundo cinza escuro e redução de opacidade:
                label.setStyleSheet("background-color: #555555; border-radius: 10px; border: 2px solid #333333;")
                opacidade = QGraphicsOpacityEffect(label)
                opacidade.setOpacity(0.3)
                label.setGraphicsEffect(opacidade)

    def iniciar_logica(self):
        self.candidatos = list(self.aves_disponiveis)
        self.fase = 1
        self.btn_pronto.hide()
        self.label_status.hide()
        self.area_perguntas.show()
        self.label_pergunta.setText("Sua ave está nas\nduas primeiras linhas?")

    def processar_resposta(self, sim):
        if self.fase == 1:
            self.candidatos = self.candidatos[:8] if sim else self.candidatos[8:]
            self.label_pergunta.setText("Sua ave está nas\nduas colunas da esquerda?")
        
        elif self.fase == 2:
            if sim:
                # Filtra colunas 1 e 2 dentro dos candidatos atuais
                self.candidatos = [self.candidatos[0], self.candidatos[1], self.candidatos[4], self.candidatos[5]]
            else:
                # Filtra colunas 3 e 4
                self.candidatos = [self.candidatos[2], self.candidatos[3], self.candidatos[6], self.candidatos[7]]
            self.label_pergunta.setText("Sua ave está na PRIMEIRA das\nduas linhas que sobraram?")

        elif self.fase == 3:
            self.candidatos = self.candidatos[:2] if sim else self.candidatos[2:]
            self.label_pergunta.setText("Ela é a PRIMEIRA ave da esquerda\ndas duas que restaram?")

        elif self.fase == 4:
            res = self.candidatos[0] if sim else self.candidatos[1]
            self.candidatos = [res] # Garante que só sobra ela para o visual
            self.label_pergunta.setText(f"O SISTEMA ADIVINHOU:\n\nSua ave é o(a) {res.upper()}!")
            self.btn_sim.hide()
            self.btn_nao.hide()
        
        self.atualizar_visual_eliminadas() # Chama a função de deixar cinza
        self.fase += 1

# TelaCreditos
class TelaCreditos(QWidget):
    def __init__(self, voltar):
        super().__init__()
        l = QVBoxLayout(self); l.setAlignment(Qt.AlignCenter)
        t = QLabel("DESENVOLVEDORES"); t.setStyleSheet("font-size: 50px; color: #f1c40f; font-weight: bold;")
        l.addWidget(t, alignment=Qt.AlignCenter)
        nomes = ["Gustavo Corrêa de Camargo", "Emanuel de Jesus Faustino Afonso ", "Igor Klemann Wendling", "Alysson da Silva Pereira", "Vinicius Gabriel Rodrigues Medrades"]
        for n in nomes:
            lbl = QLabel(n); lbl.setStyleSheet("font-size: 30px; color: white;")
            l.addWidget(lbl, alignment=Qt.AlignCenter)
        b = QPushButton("VOLTAR"); b.setFixedSize(200, 60); b.clicked.connect(voltar); l.addWidget(b, alignment=Qt.AlignCenter)

class MenuPrincipal(QWidget):
    def __init__(self, j, c):
        super().__init__()
        l = QVBoxLayout(self); l.setAlignment(Qt.AlignCenter)
        t = QLabel("GAME DAS AVES"); t.setStyleSheet("font-size: 70px; color: #2ecc71; font-weight: bold; margin-bottom: 50px;")
        l.addWidget(t, alignment=Qt.AlignCenter)
        for txt, f in [("INICIAR", j), ("CRÉDITOS", c), ("SAIR", QApplication.instance().quit)]:
            btn = QPushButton(txt); btn.setFixedSize(400, 80); btn.setStyleSheet("font-size: 20px; font-weight: bold;"); btn.clicked.connect(f); l.addWidget(btn, alignment=Qt.AlignCenter)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = QStackedWidget()
    janela.resize(1920, 1080)
    janela.setStyleSheet("background-color: #2c3e50;")
    janela.setWindowTitle("Jogo Proposicional")

    def ir_m():
        janela.removeWidget(janela.widget(2))
        janela.addWidget(TelaJogo(ir_m))
        janela.setCurrentIndex(0)

    janela.addWidget(MenuPrincipal(lambda: janela.setCurrentIndex(2), lambda: janela.setCurrentIndex(1)))
    janela.addWidget(TelaCreditos(ir_m))
    janela.addWidget(TelaJogo(ir_m))

    janela.show()
    sys.exit(app.exec())