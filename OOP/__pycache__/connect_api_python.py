#How to connect the api in python
#https://pokeapi.co
#https://pokeapi.co/api/v2/
#for check response status
#https://developer.mozilla.org/en-US/docs/Web/HTTP/Status
import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    #print(response) #http status code [200] 200 means respons ewas ok
    if response.status_code == 200: #response is json froamt: key , value pair
        #print(f"Data retrived:")
        pokemon_data = response.json()
        # print(pokemon_data)
        return pokemon_data
    
    else:
        print(f"Failed to retrive the data {response.status_code}: ")

pokemon_name = "Typhlosion" #"pikachu"
pokemon_info = get_pokemon_info(pokemon_name)
#pokemon is dictionary: if it is dictionary then run following code

if pokemon_info:
    print(f"Name: {pokemon_info["name"].capitalize()}")
    print(f"ID:{pokemon_info["id"]}")
    print(f"Height:{pokemon_info["height"]}")
    print(f"Width: {pokemon_info["weight"]}")
    