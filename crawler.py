import requests
from bs4 import BeautifulSoup

url = "https://fastapi.tiangolo.com/"

r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")

for s in soup(["script","style"]):
    s.extract()

text = soup.get_text()
clean = " ".join(text.split())

open("data.txt","w",encoding="utf-8").write(clean)

print("Saved data.txt")
