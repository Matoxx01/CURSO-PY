import requests, os, time
from bs4 import BeautifulSoup

os.system('cls')

url = "https://stackoverflow.com/questions"

respuesta = requests.get(url)
texto = respuesta.text
soup = BeautifulSoup(texto, 'html.parser')

preguntas = soup.select('.s-post-summary')

palabra = "kali"

while True:

    for pregunta in preguntas:
        titulo = pregunta.select_one('.s-link').text.strip()
        enlace = pregunta.select_one('.s-link')['href']
        votos = pregunta.select_one('.s-post-summary--stats-item-number').text.strip()
        
        print(f'Título: {titulo}')
        print(f'Enlace: https://stackoverflow.com{enlace}')
        print(f'Votos: {votos}')
        print('---')