import os
os.system("clear")
import requests

print("\033[34mWelcome to my tool boss")
print("\033[33mTool's owner:\033[33m MR VOUMIK")

ip = input("Enter your ip address: ")
req = requests.get("http://ip-api.com/json/" + ip)
text = req.json()

print(f"Country      : {text['country']}")
print(f"CountryCode  : {text['countryCode']}")
print(f"Region       : {text['region']}")
print(f"RegionName   : {text['regionName']}")
print(f"City         : {text['city']}")
print(f"Zip          : {text['zip']}")
print(f"Lat          : {text['lat']}")
print(f"Lon          : {text['lon']}")
print(f"Timezone     : {text['timezone']}")
print(f"ISP          : {text['isp']}")
print(f"Org          : {text['org']}")
print(f"AS           : {text['as']}")
print(f"Status       : {text['status']}")
print(f"Query IP     : {text['query']}")