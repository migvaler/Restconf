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
host = "192.168.0.101"
url= f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/ip/access-list"

payload = {
    "Cisco-IOS-XE-native:access-list":{
        "Cisco-IOS-XE-acl:extended": [{
            "name": "exam_breaker",
            "access-list-seq-rule": [
               {
                    "sequence": "10",
                    "ace-rule": {
                    "action": "deny",
                    "protocol": "ip",
                    "host-address": "10.10.10.2",
                    "dst-host-address": "10.10.30.2"
                                }
               }
            ]
        }
        ]
    }
}

response = requests.patch(url=url,auth=(username,password),headers=headers,data=json.dumps(payload),verify=False)
print(response.status_code)
print(response.text)