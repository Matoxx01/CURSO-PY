import os, time
from ..gestion.crud import save

def payTaxes(saves=False):
    print("Paying taxes...")
    mtime(1)
    cls()
    if saves:
        cls()
        save()
        mtime(1)
        cls()

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def mtime (n):
    time.sleep(n)