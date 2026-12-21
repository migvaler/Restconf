import json
import os
from dotenv import load_dotenv
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()

username = os.getenv("RESTCONF_USERNAME")
password = os.getenv("RESTCONF_PASSWORD")

devices = [
    {
        "name": "SW1",
        "host": "192.168.0.100",
        "interfaces":[
            {"name":"1/0/24", "ip": "172.16.10.1", "mask":"255.255.255.0"},
        ]
    },
    {
        "name": "SW2",
        "host": "192.168.0.101",
        "interfaces":[
            {"name":"1/0/24", "ip": "172.16.10.2", "mask":"255.255.255.0"},
        ]
    }
]


def create_payload(interface):
    payload = {
        "Cisco-IOS-XE-native:interface": {
            "GigabitEthernet": [
                {
                    "name": "1/0/24",
                    "switchport-conf": {
                        "switchport": False
                    },
                    "ip": {
                        "address": {
                            "primary": {
                                "address": interface.get("ip"),
                                "mask": interface.get("mask")
                            }
                        }
                    }
                }
            ]
        }
    }
    return payload
    
def ip_config(host, interface):
    url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface/"
    headers = {
        "Content-Type":"application/yang-data+json",
        "Accept":"application/yang-data+json",
    }
    payload = create_payload(interface)
    try:
       response = requests.patch(url=url, headers=headers, auth=(username,password), data = json.dumps(payload),verify=False)
       response.raise_for_status()
       if response.status_code == 204:
           print(f"Device {host} was configured successfully")
    except requests.RequestException as exc:
            
            if response.status_code == 401:
                print (f"Error {response.status_code} connecting to {host}. Please check username or password")
            elif response.status_code == 400:
                print(f"Error {response.status_code} connecting to {host}. Please check your payload")
                print(response.text)
            elif response.status_code == 404:
                print(f"Error {response.status_code} connecting to {host}. Resource not found. Please check URL")    
            else:
                print(f"Error {response.status_code} connecting to {host}. Something went wrong")
        

if __name__=="__main__":
    for device in devices:
        print(device.get("host"))
        ip_config(device.get("host"), device["interfaces"][0])
    