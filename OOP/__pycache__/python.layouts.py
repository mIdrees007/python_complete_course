#PyQt5 Introduction

import sys #system variable

from PyQt5.QtWidgets import (QApplication, QMainWindow, 
                            QLabel,QWidget, QVBoxLayout, QHBoxLayout,
                            QGridLayout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.initUI()
       
    def initUI(self):
        central_widget = QWidget()
        #central widget is added to main  window
        self.setCentralWidget(central_widget) #self is window object

        #creating labels

        label1 = QLabel("#1", self)
        label2 = QLabel("#2", self)
        label3 = QLabel("#3", self)
        label4 = QLabel("#4", self)
        label5 = QLabel("#5", self)

        #setc colors

        label1.setStyleSheet("background-color:red;")
        label2.setStyleSheet("background-color:yellow;")
        label3.setStyleSheet("background-color:green;")
        label4.setStyleSheet("background-color:blue;")
        label5.setStyleSheet("background-color:purple;")

        #vertical layout manager

        # vbox = QVBoxLayout()#call the constructor

        # vbox.addWidget(label1)
        # vbox.addWidget(label2)
        # vbox.addWidget(label3)
        # vbox.addWidget(label4)
        # vbox.addWidget(label5)
        # #central widgets
        # central_widget.setLayout(vbox)
        

        # #for horizontal 
        # hbox = QHBoxLayout()#call the constructor
        # hbox.addWidget(label1)
        # hbox.addWidget(label2)
        # hbox.addWidget(label3)
        # hbox.addWidget(label4)
        # hbox.addWidget(label5)
        # #central widgets
        # central_widget.setLayout(hbox)

         #for horizontal 
        grid = QGridLayout()#call the constructor
        grid.addWidget(label1, 0, 0)#row =0, column = 0
        grid.addWidget(label2,0, 1)
        grid.addWidget(label3, 1, 0)
        grid.addWidget(label4, 1, 1)
        grid.addWidget(label5, 2, 2)
        #central widgets
        central_widget.setLayout(grid)
        



def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()
