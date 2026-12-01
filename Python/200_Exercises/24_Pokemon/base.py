import requests

poke = input("What pokemon do you want? ")
print()

pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/"+poke).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer

print("Your pokemons name is "+ pokemon["name"])
print("Your pokemons weight is "+str(pokemon["weight"])+"lbs")
print("Your pokemons ID is #"+str(pokemon["id"]))
print("Your pokemons base exp is "+ str(pokemon["base_experience"]))
print("Your pokemons hight is "+str(pokemon["height"])+"ft tall")
print("Your pokemons type is "+str(pokemon["types"][0]["type"]["name"]))