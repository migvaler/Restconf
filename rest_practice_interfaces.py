import requests
import json
import urllib3
from requests.auth import HTTPBasicAuth
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

router1 = {
    "management_ip": "192.168.0.11",
    "username": "miguel",
    "password": "cisco",
    "g1_ip":"172.16.10.1",
    "g2_sub1_vlan": 20,
    "g2_sub1_ip": "172.16.20.1",
    "g2_sub2_vlan": 21,
    "g2_sub2_ip": "172.16.21.1"

}

router2 = {
    "management_ip": "192.168.0.12",
    "username": "miguel",
    "password": "cisco",
    "g1_ip":"172.16.10.2",
    "g2_sub1_vlan": 30,
    "g2_sub1_ip": "172.16.30.1",
    "g2_sub2_vlan": 31,
    "g2_sub2_ip": "172.16.31.1"

}

router3 = {
    "management_ip": "192.168.0.13",
    "username": "miguel",
    "password": "cisco",
    "g1_ip":"172.16.10.3",
    "g2_sub1_vlan": 40,
    "g2_sub1_ip": "172.16.40.1",
    "g2_sub2_vlan": 41,
    "g2_sub2_ip": "172.16.41.1"

}

device_list = [router1, router2, router3]


def config_maker(management_ip, username, password, g1_ip, g2_sub1_vlan, g2_sub1_ip, g2_sub2_vlan, g2_sub2_ip):
    url = f"https://{management_ip}:443/restconf/data/Cisco-IOS-XE-native:native/interface/GigabitEthernet"
    headers = {
        "Accept": "application/yang-data+json", 
        "Content-Type": "application/yang-data+json"
        }
    payload = {
    "Cisco-IOS-XE-native:GigabitEthernet": [
        {
            "name": "1",
            "description": "RESTCONF MANAGED",
            "ip": {
                "address": {
                    "primary": {
                        "address": g1_ip,
                        "mask": "255.255.255.192"
                    }
                }
            }
        },
        {
            "name": "2",
            "description": "LAN Connection"
        },
        {
            "name": f"2.{g2_sub1_vlan}",
            "description": f"VLAN {g2_sub1_vlan} Subinterface",
            "encapsulation": {
                "dot1Q": {
                    "vlan-id": g2_sub1_vlan
                }
            },
            "ip": {
                "address": {
                    "primary": {
                        "address": g2_sub1_ip,
                        "mask": "255.255.255.0"
                    }
                }
            }
        },
        {
            "name": f"2.{g2_sub2_vlan}",
            "description": f"VLAN {g2_sub2_vlan} Subinterface",
            "encapsulation": {
                "dot1Q": {
                    "vlan-id": g2_sub2_vlan
                }
            },
            "ip": {
                "address": {
                    "primary": {
                        "address": g2_sub2_ip,
                        "mask": "255.255.255.0"
                    }
                }
            }
        }
    ]
    }

    resp = requests.patch(url=url, headers=headers, auth=HTTPBasicAuth(username, password), json=payload, verify=False)
    print(f"Status Code: {resp.status_code}")

for router in device_list:
    #print(router)
    response = config_maker(**router)

    

