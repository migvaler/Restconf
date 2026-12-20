import json
import requests
import urllib3
import os
from dotenv import load_dotenv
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
        "name":"SWA",
        "host":"192.168.0.100",
        "interfaces":[
            {"name":"1/0/1","vlan": 10},
            {"name":"1/0/2","vlan": 10},
            {"name":"1/0/3","vlan":20},
            {"name":"1/0/4","vlan": 20},
            ]
    },
    {
        "name": "SWB",
        "host": "192.168.0.101",
        "interfaces":[
            {"name":"1/0/1","vlan": 30},
            {"name":"1/0/2","vlan": 30},
            {"name":"1/0/3","vlan":40},
            {"name":"1/0/4","vlan": 40},
            ]
    }
]



def create_payload(interfaces):
    payload = {
        "Cisco-IOS-XE-native:GigabitEthernet":[]
    }

    for interface in interfaces:
        payload["Cisco-IOS-XE-native:GigabitEthernet"].append(
        {
          "name": interface.get("name"),
          "switchport-config": {
            "switchport": {
              "Cisco-IOS-XE-switch:access": {
                "vlan": {
                  "vlan": interface.get("vlan")
                }
              },
              "Cisco-IOS-XE-switch:mode": {
                "access": {}
              }
            }
          }
        }
        )
    return payload

def configure_devices_interfaces(host, payload):
    url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface/GigabitEthernet"
    try: 
        response = requests.patch(url=url,auth=(username,password),headers=headers,data=json.dumps(payload),verify=False)
        response.raise_for_status()
        if response.status_code == 204:
            print(f"Device '{device.get("name")}' was configured successfully")
        #else:
            #print(response.status_code)
    except requests.RequestException as exc:
        print(f"{device['name']} Connection error ({device['host']}): {exc}")
        print(f"{device['name']} HTTP {response.status_code}")
        if response.status_code == 401:
            print (f"Error {response.status_code} connecting to {device.get("name")}. Please check username or password")
        elif response.status_code == 400:
            print(f"Error {response.status_code} connecting to {device.get("name")}. Please check your payload")
        elif response.status_code == 404:
            print(f"Error {response.status_code} connecting to {device.get("name")}. Resource not found. Please check URL")    
        else:
            print(f"Error {response.status_code} connecting to {device.get("name")}. Something went wrong")    
for device in devices:
    payload = (create_payload(device.get("interfaces")))
    response = configure_devices_interfaces(device.get("host"), payload)
