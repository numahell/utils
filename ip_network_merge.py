"""
This module list networks collpased from a json file with many IP networks
"""

import ipaddress
import json
from pathlib import Path

FILENAME = "ips.json"
file_location = Path(".") / FILENAME
ipnet_list = None

with open(file_location, 'r') as list_ip_file:

    response_ips = json.load(list_ip_file)
    ipnet_list = response_ips["PublicIps"]

if ipnet_list:
    ipnet_collapsed = ipaddress.collapse_addresses([ipaddress.IPv4Network(ipnet) for ipnet in ipnet_list])
    ipnet_collapsed_list = [ipaddr.exploded for ipaddr in ipnet_collapsed]
    print(" ".join(ipnet_collapsed_list))
