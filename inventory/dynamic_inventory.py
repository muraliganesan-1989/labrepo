#!/usr/bin/env python3
"""Simple dynamic inventory for AAP lab - outputs Ansible JSON inventory."""
import json

hosts = {
    "webservers": ["web1.lab.local", "web2.lab.local"],
    "appservers": ["app1.lab.local"],
    "databases": ["db1.lab.local"],
}

inventory = {
    "_meta": {"hostvars": {}},
    "all": {"children": ["webservers", "appservers", "databases"]},
    "webservers": {"hosts": hosts["webservers"]},
    "appservers": {"hosts": hosts["appservers"]},
    "databases": {"hosts": hosts["databases"]},
}

ip_map = {
    "web1.lab.local": "192.168.1.20",
    "web2.lab.local": "192.168.1.21",
    "app1.lab.local": "192.168.1.22",
    "db1.lab.local": "192.168.1.23",
}
for h in sum(hosts.values(), []):
    inventory["_meta"]["hostvars"][h] = {"ansible_host": ip_map.get(h, h)}

print(json.dumps(inventory, indent=2))
