import pyshark

interfaces = pyshark.tshark.tshark.get_tshark_interfaces()
for i in interfaces:
    print(f"Name: {i.name}, Description: {i.description}")
