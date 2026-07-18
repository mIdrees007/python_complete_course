#https://openweathermap.org --> website -->API to fetch real time data

import sys # system
from PyQt5.QtWidgets import (QApplication, QWidget,QLabel, QLineEdit,
                             QPushButton, QVBoxLayout)
import requests 
from PyQt5.QtCore  import Qt #PYQt4 is packet and Qtocre is module: QT is for alignemnt

class WeatherApp(QWidget): # QWidget is parent tthe class
    def __init__(self):
        super().__init__()

        self.city_label = QLabel("Enter city name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_buttton = QPushButton("Get Weather", self)
        self.temperature_label = QLabel("70°F", self)
        self.emoji_label = QLabel("☀️", self)
        self.description_label = QLabel("Sunny", self)

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        #handle widgets
        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_buttton)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_buttton.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        #set style sheet

        self.setStyleSheet("""
                        QLabel,QPushButton{
                            font-family:calibri
                           }

                        QLabel#city_label{
                            font-size: 40px;
                            font-style: italic;
                           }

                        QLineEdit#city_input{
                            font-size: 40px;
                           }

                        QPushButton#get_weather_button{
                            font-size: 30px;
                            font-weight: bold;
                           }
                        QLabel#temperature_label {
                            font-size: 75px;
                           }

                        QLabel#emoji_label{
                            font-size: 100px;
                            font-family:Segoe UI emoji;
                           }

                        QLabel#description_label{
                           
                            font-size: 50px;
                           }
                            """)
        self.get_weather_buttton.clicked.connect(self.get_weather)
        
    def get_weather(self):
        #print(f"You get the weather.")
        #creatin local variables

        #copy the key: https://home.openweathermap.org/api_keys
        api_key = "c2c6f6d6cd6e6d1f45ff5c11095bb9cf" #"6a77c6f9a611a88e3134609d46a4e14e" 

        city_name = self.city_input.text() #for example: mianwali, lahore, stores in city_name

        #visit the link: https://openweathermap.org/api/current?collection=current_forecast#name


        #https://api.openweathermap.org/data/2.5/weather?q={city name}&appid={API key} replace: city name and API Key with your own
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data  = response.json()
            print(f"{data}")
            if data["cod"] == 200:
                #if it is true then call the weather display function
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:#404 or 200 problem
            #print(response.status_code)
            match response.status_code:
                case  400:
                    print("Bad request\nPlease chek your input")
                case  401:
                    print("Unauthorized\nInvalid API Key")
                case  403:
                    print("Forbidden\nAccess is denied")
                case  404:
                    print("Not Found\nCity not found")
                case  500:
                    print("Internal Server Error\nPlease try again letter")
                case  502:
                    print("Bad Gateway\nInvalid response from the server")
                case  503:
                    print("Service Unavailable\nServer is down")
                case  504:
                    print("Gateway Timeout\nNo response from the server")
                case _: #wildcard: it means else in match case
                    print(f"HTTP error occured\n{http_error}")

                
                
        except requests.exceptions.RequestException: #network problem, invalid url probelms
            pass




        # else: #city not found
        #     print(data)
    def display_error(self, message):
        pass

    def display_weather(self, data):
        print(data)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())