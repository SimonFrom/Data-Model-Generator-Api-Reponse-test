import requests

from people import People

BASE_URL = "https://swapi.info/api"

def getPerson(personId: int) -> People:
    response = requests.get(f"{BASE_URL}/people/{personId}")
    response.raise_for_status()
    return People(**response.json())

person = getPerson(1)

persons = [getPerson(1), getPerson(2), getPerson(3)]
print(persons[0].name)
print(persons[1].name)
print(persons[2].name)




