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
            {"type":"GigabitEthernet", "name":"1/0/24", "ip": "172.16.10.1", "mask":"255.255.255.0"},
            {"type":"vlan", "name":"10", "ip": "10.10.10.1", "mask":"255.255.255.0"},
            {"type":"vlan", "name":"20", "ip": "10.10.20.1", "mask":"255.255.255.0"},
        ]
    },
    {
        "name": "SW2",
        "host": "192.168.0.101",
        "interfaces":[
            {"type":"GigabitEthernet", "name":"1/0/24", "ip": "172.16.10.2", "mask":"255.255.255.0"},
            {"type":"vlan", "name":"30", "ip": "10.10.30.1", "mask":"255.255.255.0"},
            {"type":"vlan", "name":"40", "ip": "10.10.40.1", "mask":"255.255.255.0"},
        ]
    }
]

def create_payload(device: dict) -> dict:
    gigabit_interfaces = []
    vlan_interfaces = []

    for iface in device.get("interfaces", []):
        iface_type = iface.get("type", "").lower()
        ip_config = {
            "address": {
                "primary": {
                    "address": iface.get("ip"),
                    "mask": iface.get("mask"),
                }
            }
        }

        if iface_type == "gigabitethernet":
            gigabit_interfaces.append({
                "name": iface.get("name"),
                "switchport-conf": {"switchport": False},
                "ip": ip_config,
            })
        elif iface_type == "vlan":
            name = iface.get("name")
            vlan_interfaces.append({
                "name": int(name) if str(name).isdigit() else name,
                "ip": ip_config,
            })

    interfaces_body = {}
    if gigabit_interfaces:
        interfaces_body["GigabitEthernet"] = gigabit_interfaces
    if vlan_interfaces:
        interfaces_body["Vlan"] = vlan_interfaces

    return {"Cisco-IOS-XE-native:interface": interfaces_body}


def config_interface(device):
    host = device.get("host")
    url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/interface/"
    headers = {
            "Content-Type":"application/yang-data+json",
            "Accept":"application/yang-data+json",
            }
    response = requests.patch(url=url, headers=headers, auth=(username, password), data = json.dumps(create_payload(device)), timeout=15, verify=False)
    response.raise_for_status()
    if response.status_code == 204:
        print(f"{device.get("name")} was configured successfuly")
   
    return {"name": device["name"], "status": response.status_code}

for device in devices:
    try:
        response = config_interface(device)
    except requests.RequestException as exc:
        response = exc.response
        if response.status_code == 401:
            print(f"Check credentials for device: {device.get("name")}")
        else:
            print(exc)

#payloads_by_device = {
#    device["name"]: create_payload(device)
#    for device in devices
#}
