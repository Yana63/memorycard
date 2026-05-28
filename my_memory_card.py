
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *
from random import shuffle, randint
class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
question_list = [ 
    Question('Какого цвета нет в флаге России?', 'черный', 'красный', 'синий', 'белый'),
    Question('Выбери перевод слова "переменная"', 'variable','changing', 'vertical', 'close'),
    Question('Государственный язык Бразилии', 'Испанский', 'Русский', 'Английский','Итальянский')
]

def next_question():
    main_win.total += 1
    itog = main_win.score / main_win.total * 100
    cur_question = randint(0, len(question_list) - 1)
    if cur_question >= len(question_list):
        cur_question = 0
    q = question_list[cur_question]
    ask(q)
    print(f'Статистика\n всего вопросов:{main_win.total}\n правильных ответов:{main_win.score}\n рейтинг:{itog}')

def show_corect(res):
    result.setText(res)
    show_result()
def check_answer():
    if answers[0].isChecked():
        show_corect('Правильно')
        main_win.score += 1
    else:
        show_corect('Неверно')
def click_ok():
    if but_ok.text() == 'Ответить':
        check_answer()
    else:
        next_question()
def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)

    question.setText(q.question)
    result1.setText(q.right_answer)
    show_question()
    
def show_result():
    RadioGroupBox.hide()
    vseresult.show()
    but_ok.setText('Следующий вопрос')
def show_question():
    vseresult.hide()
    RadioGroupBox.show()
    but_ok.setText('Ответить')
    knopki.setExclusive(False)
    but_1.setChecked(False)
    but_2.setChecked(False)
    but_3.setChecked(False)
    but_4.setChecked(False)
    knopki.setExclusive(True)

app = QApplication([])
main_win = QWidget()
main_win.resize(300, 200)
main_win.setWindowTitle('Memory Card')

RadioGroupBox = QGroupBox('Варианты ответов')
but_1 = QRadioButton('Энцы')
but_2 = QRadioButton('Смурфы')
but_3 = QRadioButton('Чулымцы')
but_4 = QRadioButton('Алеуты')
knopki = QButtonGroup()
knopki.addButton(but_1)
knopki.addButton(but_2)
knopki.addButton(but_3)
knopki.addButton(but_4)
layoutH = QHBoxLayout()
layoutV = QVBoxLayout()
layoutVV = QVBoxLayout()
layoutV.addWidget(but_1)
layoutV.addWidget(but_2)
layoutVV.addWidget(but_3)
layoutVV.addWidget(but_4)
layoutH.addLayout(layoutV)
layoutH.addLayout(layoutVV)
RadioGroupBox.setLayout(layoutH)
result = QLabel('Правильно/Неправильно')
result1 = QLabel('Правильно')
but_ok = QPushButton('Ответить')
vseresult = QGroupBox('Результаты теста')
layout1 = QVBoxLayout()
layout1.addWidget(result)
layout1.addWidget(result1, alignment= Qt.AlignCenter)
vseresult.setLayout(layout1)
layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()
question = QLabel("Какой национальности не существует?")
layout_line1.addWidget(question, alignment= (Qt.AlignVCenter | Qt.AlignHCenter))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(vseresult)
vseresult.hide()
layout_line3.addWidget(but_ok, stretch=3)
main_layout = QVBoxLayout()
main_layout.addLayout(layout_line1, stretch=2)
main_layout.addLayout(layout_line2, stretch=8)
main_layout.addLayout(layout_line3, stretch=1)
answers = [but_1, but_2, but_3, but_4]
main_win.score = 0
main_win.total = 0
next_question()
but_ok.clicked.connect(click_ok)


main_win.setLayout(main_layout)
main_win.show()
app.exec_()

