#PyQt5 Introduction

import sys #system variable

from PyQt5.QtWidgets import (QApplication, QMainWindow, QCheckBox)
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.checkbox = QCheckBox("Do you like food?", self)#call constructor of QCheckbox class

        self.initUI()
       
    def initUI(self):
        #initialize the user interface
        self.checkbox.setGeometry(0, 0, 500, 100)
        self.checkbox.setStyleSheet("font-size:30px;"
                                 "font-family:Arial;")
        
        self.checkbox.setChecked (False) #true

        self.checkbox.stateChanged.connect(self.checkbox_changed)

    def checkbox_changed(self, state): #state parameter will be provided to us when we operate to checkbox
        #print(state)
        if state == Qt.Checked:
            print("You like food")
        else:
            print("You do not like food")



def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()
