from httpx import patch
from time import sleep
from pystyle import Colors, Colorate
import os





def rb(text):
        return (Colorate.Horizontal(Colors.rainbow,text))


os.system("cls")
print(rb(""" ▌ ▐·      ▪   ▄▄· ▄▄▄ .    ▄▄▌   ▄▄▄·  ▄▄ • 
▪█·█▌▪     ██ ▐█ ▌▪▀▄.▀·    ██•  ▐█ ▀█ ▐█ ▀ ▪
▐█▐█• ▄█▀▄ ▐█·██ ▄▄▐▀▀▪▄    ██▪  ▄█▀▀█ ▄█ ▀█▄
 ███ ▐█▌.▐▌▐█▌▐███▌▐█▄▄▌    ▐█▌▐▌▐█ ▪▐▌▐█▄▪▐█
. ▀   ▀█▄▀▪▀▀▀·▀▀▀  ▀▀▀     .▀▀▀  ▀  ▀ ·▀▀▀▀ 

https://discord.gg/disrussia
                                                                             """))                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            



                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
token = input(rb("token : "))
id = input(rb("Voice channel id : "))


    


array = ["amsterdam",
        "brazil",
        "dubai",
        "eu_central",
        "eu_west",
        "europe",
        "frankfurt",
        "hongkong",
        "india",
        "japan",
        "london",
        "russia",
        "singapore",
        "southafrica",
        "south_korea",
        "sydney",
        "us_central",
        "us_east",
        "us_south",
        "us_west"
        ]
while True:
    for rtc_region in array:
        patch(f"https://discord.com/api/v9/channels/{id}",json={"rtc_region":rtc_region},headers={"authorization":token}).json()
        print(rb(f"Start Lagging..."))
        sleep(0.37)

