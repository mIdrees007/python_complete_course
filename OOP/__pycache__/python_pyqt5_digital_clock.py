import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, Qt, QTime
from PyQt5.QtGui import QFont, QFontDatabase

class DigitalCLock(QWidget):
    def __init__(self):
        super().__init__()

        self.time_label = QLabel(self)
        self.timer = QTimer(self)


        self.initUI()

    #define layout 
    def initUI(self):
        self.setWindowTitle = "Digital CLock"
        self.setGeometry = (6000, 6000, 6000, 6000)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)

        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet("font-size:150px;"
                                    #   "font-family:Arial;"
                                      "color:hsl(108, 98%, 50%);"
                                      )
        self.setStyleSheet("background-color:black;")
        font_id = QFontDatabase.addApplicationFont("/home/junaid/Desktop/OOP/__pycache__/DS-DIGI.TTF")
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        my_font = QFont(font_family, 150)
        self.time_label.setFont(my_font)
        
        self.timer.timeout.connect(self.update_time)

        self.timer.start(1000)

        self.update_time()

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalCLock()
    clock.show()
    sys.exit(app.exec_())