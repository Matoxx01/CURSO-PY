from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from pathlib import Path
from string import Template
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

plantilla = Path("plantilla.html").read_text("utf-8")
template = Template(plantilla)
credenciales = {
    "user": "Matias"
    }
# htmlv = template.substitute(credenciales)
htmlv = template.substitute(user="Matias")

body = MIMEText(htmlv, "html")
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
