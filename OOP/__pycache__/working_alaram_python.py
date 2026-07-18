# Python Alaram CLock

import time
import datetime
import pygame

def set_alaram(alarm_time): # string representation of time ex."23:00:00"
    print(f"Alaram set for '{alarm_time}' ")
    sound_file = "/home/junaid/Desktop/OOP/__pycache__/Lost Myself - Lalanne.mp3" #relatice or absolute

    is_running = True

    while is_running:

        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm_time:
            print(f"Wake bro, time to satrt the wokr! 😴")
            is_running = False


            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                time.sleep(1)

        time.sleep(1)

if __name__ == "__main__":
    alarm = input("Enter the Alaram time(HH:MM:SS):")
    set_alaram(alarm)