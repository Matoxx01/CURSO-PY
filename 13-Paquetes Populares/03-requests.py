import requests, os

url = "https://jsonplaceholder.typicode.com/users"

r = requests.get(url, timeout=10)

os.system("cls")

print(r.status_code)

input("Press Enter to continue...")
os.system("cls")

print(r)

input("Press Enter to continue...")
os.system("cls")

print(r.text)

input("Press Enter to continue...")
os.system("cls")

r = r.json()

for user in r:
    print(user["name"], " | ", user["email"])

input("Press Enter to continue...")
os.system("cls")

url = "https://jsonplaceholder.typicode.com/users/1"

r = requests.get(url, timeout=10)

print(r.json())

input("Press Enter to continue...")
os.system("cls")

url = "https://jsonplaceholder.typicode.com/users/2"
apikey = "1234567890abcdef1234567890abcdef"
headers = {
    "Authorization": f"Bearer {apikey}" # Depende de la API su estructura 
}

r = requests.delete(url, timeout=10, headers=headers)

print(r)