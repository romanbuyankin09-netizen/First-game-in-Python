from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from random import randint

app = QApplication([])
main_win = QWidget()
main_win.resize(400, 300)
main_win.setWindowTitle('Лотерея')
button = QPushButton('Испытать удачу')
text = QLabel('Нажми, чтобы узнать победителя')
winner_1 = QLabel('?')
winner_2 = QLabel('?')

line = QVBoxLayout()
line.addWidget(text, alignment = Qt.AlignCenter)
line.addWidget(winner_1, alignment = Qt.AlignCenter)
line.addWidget(winner_2, alignment = Qt.AlignCenter)
line.addWidget(button, alignment = Qt.AlignCenter)
main_win.setLayout(line)

def show_winner():
    number_1 = randint(1, 9)
    winner_1.setText(str(number_1))
    number_2 = randint(1, 9)
    winner_2.setText(str(number_2))
    if number_1 == number_2:
        text.setText('Вы выйграли! Сыграйте снова')
    else:
        text.setText('Вы проиграли! Сыграйте снова')

button.clicked.connect(show_winner)

main_win.show()
app.exec_()