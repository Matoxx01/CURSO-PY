from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Crear opciones de Chrome
options = webdriver.ChromeOptions()

# Mantener la ventana abierta después de que el script termine (útil para depuración)
options.add_experimental_option('detach', True)

# Abrir en modo incógnito
options.add_argument('--incognito')

# Inicializar el driver usando webdriver-manager para no depender de un chromedriver manual
service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service, options=options)
browser.implicitly_wait(5)  # Espera implícita de 5 segundos

browser.get('https://www.instagram.com')

user = browser.find_element(By.NAME, 'username')
password = browser.find_element(By.NAME, 'password')

user.send_keys('usuario')
password.send_keys('contraseña')

password.send_keys(Keys.ENTER)

# Se valida el acceso