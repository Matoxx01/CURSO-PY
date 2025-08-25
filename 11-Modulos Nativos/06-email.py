from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText # Para el cuerpo del correo 
from email.mime.image import MIMEImage
from pathlib import Path
import smtplib, os
from dotenv import load_dotenv

load_dotenv()
os.system("cls")
path = Path("rata.png")

mail = os.getenv("MAIL")
password = os.getenv("PASS")

mensaje = MIMEMultipart()
mensaje["from"] = "RecetApps"
mensaje["to"] = "matiasbarrios2010@gmail.com"
mensaje["subject"] = "Esta es una prueba"

body = MIMEText("Holiwis")
image = MIMEImage(path.read_bytes())

mensaje.attach(body)
mensaje.attach(image)

# Con 'with' porque hay que cerrar la sesión
with smtplib.SMTP(host="smtp.gmail.com", port=587) as smtp:
    smtp.ehlo() # Identifica al usuario
    smtp.starttls() # Mandado encryptado

    smtp.login(mail, password)
    smtp.send_message(mensaje)
    print("Mensaje enviado")
