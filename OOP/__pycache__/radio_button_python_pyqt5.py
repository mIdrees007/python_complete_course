import sys #system variable

from PyQt5.QtWidgets import (QApplication, QMainWindow, 
                             QRadioButton, QButtonGroup)
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.radio1 = QRadioButton("Visa", self)
        self.radio2 = QRadioButton("Mastercard", self)
        self.radio3 = QRadioButton("Gift Card", self)
        self.radio4 = QRadioButton("In-Store", self)
        self.radio5 = QRadioButton("Online", self)

        self.button_group1 = QButtonGroup(self)
        self.button_group2 = QButtonGroup(self)

        self.initUI()
       
    def initUI(self):
        #initialize the user interface
        self.radio1.setGeometry(0, 0 ,300, 50)
        self.radio2.setGeometry(0, 50 ,300, 50)
        self.radio3.setGeometry(0, 100,300, 50)
        self.radio4.setGeometry(0, 150 ,300, 50)
        self.radio5.setGeometry(0, 200,300, 50)

        #apply style sheet
        self.setStyleSheet("QRadioButton{"
                           
                           "font-size:40px;"
                           "font-family:Arial;"
                           "padding:10px"
                           
                           "}")
        self.button_group1.addButton(self.radio1)
        self.button_group1.addButton(self.radio2)
        self.button_group1.addButton(self.radio3)

        self.button_group2.addButton(self.radio4)
        self.button_group2.addButton(self.radio5)

        self.radio1.toggled.connect(self.radio_button_connect)
        self.radio2.toggled.connect(self.radio_button_connect)
        self.radio3.toggled.connect(self.radio_button_connect)
        self.radio4.toggled.connect(self.radio_button_connect)
        self.radio5.toggled.connect(self.radio_button_connect)
    
    def radio_button_connect(self):
        radio_button = self.sender() #if radio button is one 1 then radio button is 1 and same for other
        if radio_button.isChecked():
            print(f"{radio_button.text()} is cheked")

 


def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()
