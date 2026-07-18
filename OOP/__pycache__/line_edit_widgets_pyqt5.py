import sys #system variable

from PyQt5.QtWidgets import (QApplication, QMainWindow, 
                             QLineEdit, QPushButton)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.line_edit = QLineEdit(self)
        self.button = QPushButton("Submit", self)
        
        self.initUI()
       
    def initUI(self):
        #initialize the user interface
        self.line_edit.setGeometry(10, 10, 200, 40)
        self.button.setGeometry(210, 10, 200, 40)
        self.line_edit.setStyleSheet("font-size:25px;"
                                     "font-family:Arial")
        
        self.button.setStyleSheet("font-size:25px;"
                                     "font-family:Arial")
        
        self.line_edit.setPlaceholderText("Enter your name")

        self.button.clicked.connect(self.submit)
        
    def submit(self):
        text = self.line_edit.text()
        print(f"Hello {text}")
        # print("You clicked the button")

 


def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()
