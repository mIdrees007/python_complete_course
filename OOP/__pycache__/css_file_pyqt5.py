import sys #system variable

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget,
                             QHBoxLayout, QPushButton)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton("#1")
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        
        self.initUI()
       
    def initUI(self):
        #initialize the user interface
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        #layout

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)

        self.button1.setObjectName("button1")

        self.button2.setObjectName("button2")


        self.button3.setObjectName("button3")
        self.setStyleSheet(""" 
                            QPushButton {
                           font-size:40px;
                           font-family:Arial;
                           padding:15px 75px;
                           margin:25px;
                           border:3px solid;
                           border-radius:15px;
                           }
                         QPushButton#button1{
                           background-color:red;
                           }

                        QPushButton#button2{
                        background-color:blue;
                           }

                           QPushButton#button3{
                             background-color:green;
                                 }
                           
                           QPushButton#button1:hover{
                           background-color:yellow;
                           }

                        QPushButton#button2:hover{
                        background-color:red;
                           }

                           QPushButton#button3:hover{
                             background-color:blue;
                                 }
                            """) #triple string used to write very long string in a organised way

def main():
    app = QApplication(sys.argv) #argv---arguments
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) #app-->object -->method-->exec execute 
    pass
if __name__ == "__main__":
    main()
