import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout

class PyQtCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.number_input = QLineEdit(self)

        self.buttons = {}
        for text in ["0","1","2","3","4","5","6","7","8","9"]:
            self.buttons[text] = QPushButton(text, self)
            self.buttons[text].clicked.connect(lambda _, t=text: self.on_button_click(t))

        self.equal_button = QPushButton("=", self)
        self.plus_button = QPushButton("+", self)
        self.minus_button = QPushButton("-", self)
        self.multiply_button = QPushButton("*", self)
        self.divide_button = QPushButton("/", self)
        self.delete_button = QPushButton("del", self)

        self.plus_button.clicked.connect(lambda: self.on_button_click("+"))
        self.minus_button.clicked.connect(lambda: self.on_button_click("-"))
        self.multiply_button.clicked.connect(lambda: self.on_button_click("*"))
        self.divide_button.clicked.connect(lambda: self.on_button_click("/"))
        self.equal_button.clicked.connect(self.calculate_result)
        self.delete_button.clicked.connect(self.clear_input)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Calculator App")

        vbox = QVBoxLayout()
        vbox.addWidget(self.number_input)

        hbox1 = QHBoxLayout()
        hbox1.addWidget(self.buttons["1"])
        hbox1.addWidget(self.buttons["2"])
        hbox1.addWidget(self.buttons["3"])
        vbox.addLayout(hbox1)

        hbox2 = QHBoxLayout()
        hbox2.addWidget(self.buttons["4"])
        hbox2.addWidget(self.buttons["5"])
        hbox2.addWidget(self.buttons["6"])
        vbox.addLayout(hbox2)

        hbox3 = QHBoxLayout()
        hbox3.addWidget(self.buttons["7"])
        hbox3.addWidget(self.buttons["8"])
        hbox3.addWidget(self.buttons["9"])
        vbox.addLayout(hbox3)

        hbox4 = QHBoxLayout()
        hbox4.addWidget(self.buttons["0"])
        hbox4.addWidget(self.equal_button)
        hbox4.addWidget(self.plus_button)
        vbox.addLayout(hbox4)

        hbox5 = QHBoxLayout()
        hbox5.addWidget(self.minus_button)
        hbox5.addWidget(self.multiply_button)
        hbox5.addWidget(self.divide_button)
        vbox.addLayout(hbox5)

        hbox6 = QHBoxLayout()
        hbox6.addWidget(self.delete_button)
        vbox.addLayout(hbox6)

        self.setLayout(vbox)

    def on_button_click(self, value):
        self.number_input.setText(self.number_input.text() + value)

    def calculate_result(self):
        try:
            result = str(eval(self.number_input.text()))
            self.number_input.setText(result)
        except Exception:
            self.number_input.setText("Error")

    def clear_input(self):    
        self.number_input.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calculator_app = PyQtCalculator()
    calculator_app.show()
    sys.exit(app.exec_())