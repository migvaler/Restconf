import json
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
username = "miguel"
password = "cisco"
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
        if response.status_code == 204:
            print(f"Device '{device.get("name")}' was configured successfully")
    except requests.RequestException as exc:
        print(f"[{device['name']}] Connection error ({device['host']}): {exc}")
        print(f"[{device['name']}] HTTP {response.status_code}")
        if response.text:
            print(response.text)


for device in devices:
    payload = (create_payload(device.get("interfaces")))
    configure_devices_interfaces(device.get("host"), payload)

#for device in devices:
#    print(create_payload(device.get("interfaces")))
#print(test.get("cd"))