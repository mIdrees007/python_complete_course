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
        self.temperature_label = QLabel( self) #
        self.emoji_label = QLabel(" ", self)#if you want some lable then use: self.temperature_label=QLabel("70FC")
        self.description_label = QLabel(" ", self)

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
            #print(f"{data}")
            if data["cod"] == 200:
                #if it is true then call the weather display function
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:#404 or 200 problem
            #print(response.status_code)
            match response.status_code:
                case  400:
                    self.display_error("Bad request:\nPlease chek your input")
                case  401:
                    self.display_error("Unauthorized:\nInvalid API Key")
                case  403:
                    self.display_error("Forbidden:\nAccess is denied")
                case  404:
                    self.display_error("Not Found:\nCity not found")
                case  500:
                    self.display_error("Internal Server Error:\nPlease try again letter")
                case  502:
                    self.display_error("Bad Gateway:\nInvalid response from the server")
                case  503:
                    self.display_error("Service Unavailable:\nServer is down")
                case  504:
                    self.display_error("Gateway Timeout:\nNo response from the server")
                case _: #wildcard: it means else in match case
                    self.display_error(f"HTTP error occured:\n{http_error}")
        

        except requests.exceptions.ConnectionError: #exception.requests.ConnectionError(*args, **kwargs)
                                                    #Aconnection error occurred
            self.display_error(f"Connection error:\nCheck your internet connection")
        
        except requests.exceptions.Timeout: #exception.requests.ConnectionError(*args, **kwargs)
            self.display_error(f"TimeoutnError:\nThe request timed out")
                                            ##The request timeout 
                                             #catching this error will catch both connecttimeout and read timeout
                
        except requests.exceptions.TooManyRedirects:  #(*arg, **kwargs) --> #too many redirects
            self.display_error(f"Too many redirects:\nCheck URL")
        except requests.exceptions.RequestException as req_errro: #network problem, invalid url probelms
            self.display_error(f"Requestn Error:\n{req_errro}")



        # else: #city not found
        #     print(data)
    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size:30px;")
        self.temperature_label.setText(message)
        #when invalid input then clear the emoji and description
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size:75px;")
        #print(data) #look for key main, main contains dictionary

        temperature_K = data["main"]["temp"] #temp is key: it has some value ex. temp:40.034
        # print(f"Temperaturer in Kelvein:{temperature_K}")
        #convert the temparature into Celsius and Faranheit

        temperature_c = temperature_K - 273.15
        temperature_f = (temperature_K * 9/5) - 459.67

        # print(f"Temperature in Celsius: {temperature_c:.2f}")
        # print(f"Temperature in Faranheight:{temperature_f:.2f}") 

        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

     
        # print(data)
        # print(weather_id)

        self.temperature_label.setText(f"{temperature_f:.0f}°F") #:.2f format specifier to two ponit after point (.)
        self.emoji_label.setText(self.get_Weather_emoji(weather_id))
        self.description_label.setText(weather_description)
    
    @staticmethod
    def get_Weather_emoji(weather_id):
        if weather_id >= 200 and weather_id <= 232:
            return "⛈️"
        elif weather_id >= 300 and weather_id <= 321:
            return "⛅"
        elif weather_id >= 500 and weather_id <= 531:
            return "🌧️"
        elif weather_id >= 600 and weather_id <= 622:
            return "🌨️"
        elif weather_id >= 701 and weather_id <= 741:
            return "🌫️"
        elif weather_id == 751:
            return "⏳"
        elif weather_id == 761:
            return "💨"
        elif weather_id == 762:
            return "🏴󠁱󠁡󠁭󠁳󠁿"
        elif weather_id == 771:
            return "🏴󠁱󠁡󠁭󠁳󠁿"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "🌞"
        elif weather_id >= 801 and weather_id <= 804:
            return "☁️"
        else:
            return ""
if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())