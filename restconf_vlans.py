import os
from dotenv import load_dotenv
import json
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()
username = os.getenv("RESTCONF_USERNAME")
password = os.getenv("RESTCONF_PASSWORD")
headers = {
    "Content-Type": "application/yang-data+json",
    "Accept": "application/yang-data+json"
    }

devices = [
    {
        "name": "SW1",
        "host": "192.168.0.100",
        "vlans":[
            {"id": 10, "name": "Finance"},
            {"id": 20, "name": "Management"}
        ]
    },
    {
        "name": "SW2",
        "host": "192.168.0.101",
        "vlans":[
            {"id":20, "name": "Management"},
            {"id":30, "name": "Engineering"}
        ]
    }
]

def configure_vlans(device: dict) -> None:
    url = f"https://{device['host']}/restconf/data/Cisco-IOS-XE-native:native/vlan/Cisco-IOS-XE-vlan:vlan-list"
    payload = {
    "Cisco-IOS-XE-vlan:vlan-list": device["vlans"]
    }

    try: 
        response = requests.patch(
        url=url, auth=(username,password),headers=headers,data=json.dumps(payload),verify=False
        )
    except requests.RequestException as exc:
        print(f"[{device['name']}] Connection error ({device['host']}): {exc}")

    print(f"[{device['name']}] HTTP {response.status_code}")
    if response.text:
        print(response.text)

for switch in devices:
    configure_vlans(switch)