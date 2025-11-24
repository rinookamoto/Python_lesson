import requests

url = "https://www.python.org/"
r = requests.get(url)

print(r.status_code)  # 200が表示されればOK
print(r.text)  # Webページの内容が表示されます