import os

os.system('cls' if os.name == 'nt' else 'clear')

class User():
   def save(self):
      print('User saved in DB')

class Session():
   def save(self):
      print('Session saved in archive')

def save(entidades):
   for entidad in entidades:
        entidad.save()

usuario = User()

session = Session()

save([session, usuario])