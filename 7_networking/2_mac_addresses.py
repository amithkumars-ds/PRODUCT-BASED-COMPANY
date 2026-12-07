mac = "A4:5E:60:12:AB:CD"

# convert mac address to bytes
mac_bytes = bytes.fromhex(mac.replace(":",""))

print(mac_bytes)
print(len(mac_bytes))
print(len(mac_bytes)*8)

# convert back to hexadecimal
print(":".join(f"{b:02X}" for b in mac_bytes))

# first byte
first_byte = mac_bytes[0]
multicast = first_byte & 1
locally_administered = (first_byte >> 1) & 1

print("Multicast:", multicast)
print("Locally administered:", locally_administered)
