import pandas as pd
import ipaddress

df = pd.read_csv("live_flows.csv")

# Convert IP addresses to integers
df["ip.src"] = df["ip.src"].apply(lambda x: int(ipaddress.ip_address(x)))
df["ip.dst"] = df["ip.dst"].apply(lambda x: int(ipaddress.ip_address(x)))

# Save as numeric CSV
df.to_csv("live_flows_numeric.csv", index=False)
