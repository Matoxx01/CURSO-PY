# Variables de entorno
import os, dotenv

dotenv.load_dotenv()

api = os.getenv("API_KEY")

print(api)