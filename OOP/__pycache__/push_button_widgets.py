#PyQt5 Introduction

import sys #system variable

from PyQt5.QtWidgets import (QApplication, QMainWindow, 
                             QPushButton, QLabel)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.button = QPushButton("Click me!", self) #self window object
        self.label = QLabel("Hello", self)
        self.initUI()
       
    def initUI(self):
        #self.button = #without self we are declaring local variable
        #USE SELF as it belongs to class of window
        self.button.setGeometry(150, 200, 200, 100) #x=150, y=200, coordinates ---> width=200, height =200
        self.button.setStyleSheet("font-size:30px")

        #connect button to a fucntion
        self.button.clicked.connect(self.on_click)
        self.button.setGeometry(150, 300, 200, 100)
        self.label.setStyleSheet("font-size:30px")
    def on_click(self):
        # print(f"Button clicked.")
        # self.button.setText("Clicked!")
        # self.button.setDisabled(True)
        self.label.setText("Goodbye!")




def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()
