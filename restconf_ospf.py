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
        "name":"SWA",
        "host":"192.168.0.100",
        "process_id": 10,
        "networks":[
            {
                "ip": "10.10.10.0",
                "wildcard": "0.0.0.255",
                "area": 0
            },
            {
                "ip": "10.10.20.0",
                "wildcard": "0.0.0.255",
                "area": 0
            },
            {
                "ip": "172.16.10.0",
                "wildcard": "0.0.0.255",
                "area": 0
            }
        ]
    },
    {
        "name": "SWB",
        "host": "192.168.0.101",
        "process_id": 10,
        "networks":[
            {
                "ip": "10.10.30.0",
                "wildcard": "0.0.0.255",
                "area": 0
            },
            {
                "ip": "10.10.40.0",
                "wildcard": "0.0.0.255",
                "area": 0
            },
            {
                "ip": "172.16.10.0",
                "wildcard": "0.0.0.255",
                "area": 0
            }
        ]
    }
]

def create_payload(process_id, network,):
    payload = {

        "Cisco-IOS-XE-ospf:router-ospf": {
            "ospf": {
                "process-id": [
                    {
                        "id": process_id,
                        "network": network
                    }
                ]
            }
        }
    }            
    return payload


def ospf_config(host,payload):
     url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/router/router-ospf"
     response = requests.patch(url=url,auth=(username,password),headers=headers,data=json.dumps(payload),verify=False)
     return response


for device in devices:
    payload = create_payload(device.get("process_id"), device.get("networks"))
    print(payload)
    response = ospf_config(device.get("host"), payload)
    print(f"INFO for {device.get("name")}: ", response.status_code, response.text)


