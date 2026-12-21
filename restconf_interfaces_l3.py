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

def create_payload(interfaces):
    print("Hello World")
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
                                "address": interfaces.get("ip"),
                                "mask": interfaces.get("mask")
                            }
                        }
                    }
                }
            ]
        }
    }
    return payload
    




payload = {
  "Cisco-IOS-XE-native:interface": {
    "GigabitEthernet": [
      
      {
        "name": "1/0/24",
        "switchport-conf": {
          "switchport": false
        },
        "ip": {
          "address": {
            "primary": {
              "address": "192.168.0.100",
              "mask": "255.255.255.0"
            }
          }
        }
      },
    ],
    "Vlan": [
      {
        "name": 1,
        "shutdown": [
          null
        ]
      }
    ]
  }
}