#PyQt5 Introduction

import sys #system variable
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap #display images
#print(os.path.exists("/home/junaid/Desktop/OOP/My_profile.jpeg"))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        #self.setGeometry(x, y, width, height)
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("/home/junaid/Desktop/OOP/My_profile.jpeg"))
        #label = QLabel("Hello", self) #self refers to window object
        #label.setFont(QFont("Arial", 40))
        # label.setGeometry(0, 0, 500, 100)
        # label.setStyleSheet("color:#34eb7a;""background:#34a2eb;"
        #                      "font-weight:bold;"
        #                      "font-style:italic;"
        #                      "text-decoration: underline")
        #label.setAlignment(Qt.AlignTop) #Vertical TOp 
        # label.setAlignment(Qt.AlignBottom)
        #label.setAlignment(Qt.AlignCenter)
        # label.setAlignment(Qt.AlignRight)
        # label.setAlignment(Qt.AlignCenter)
        # label.setAlignment(Qt.AlignLeft)
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) #CENTER & TOP
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) #CENTER & BOTTOM
        #label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter) #Center and Center
        # label.setAlignment(Qt.AlignCenter)

        #above commented code is fro writing text on the gui window

        #below code is for the displaying the images
        label = QLabel(self)
        label.setGeometry(0, 0, 250, 250)
        pixamp =QPixmap("/home/junaid/Desktop/OOP/My_profile.jpeg")
        label.setPixmap(pixamp)
        label.setScaledContents(True)
        #label.setGeometry(0, 0, label.width(), label.height())
        label.setGeometry((self.width() - label.width()) //2
                          , (self.height() - label.height())//2,
                            label.width()
                          , label.height())

def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()