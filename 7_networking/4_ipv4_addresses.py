# Objective: Understand how devices are logically addressed so they can communicate across 
# different networks.

# Requirements
# 1. Represent an IPv4 address as exactly 32 bits (4 bytes).
# 2. Implement conversion between dotted-decimal notation (192.168.1.10) and its 32-bit representation.
# 3. Validate IPv4 addresses:
#    - Exactly four octets.
#    - Each octet must be between 0 and 255.
#    - Reject malformed input.
# 4. Implement a function that determines whether two IPv4 addresses are equal.
# 5. Implement a function that determines whether an address belongs to a given network, 
#    using a subnet mask.

# Constraints
# - Python standard library only.
# - Do not use ipaddress or networking libraries.
# - Use bitwise operations where appropriate.
# - Separate validation, conversion, and network-membership logic.

def decimal_to_binary(dec:int):
    binary_digits = ""

    while dec > 0:
        digit = dec % 2
        rem = dec//2
        dec = rem

        binary_digits += (str(digit))

    return binary_digits[::-1]


def decimal_to_octets(ip_address:str):
    octets = [int(x) for x in ip_address.split(".")]

    return octets


def validate_ip(octets:list):
    if len(octets) != 4:
        raise ValueError(f"Invalid IP having {len(octets)} octets")

    for octet in octets:
        if (int(octet) < 0) or (int(octet) > 255):
            raise ValueError(f"Invalid Octet value: {int(octet)}")


def decimal_to_binary_ip(ip_address:str):
    octets = decimal_to_octets(ip_address)
    validate_ip(octets)

    decimal_ip = ""
    for octet in octets:
        decimal_ip += str(decimal_to_binary(octet)) + "."

    return decimal_ip.removesuffix(".")


ip_address = "192.168.1.10" # 1. Represent an IPv4 address as exactly 32 bits (4 bytes). 

# 2. Implement conversion between dotted-decimal notation (192.168.1.10) and its 32-bit representation.
print(ip_address, "->", decimal_to_binary_ip(ip_address))

# 3. Validate ipv4 addresses
invalid_ip = "266.1.1.1"
try:
    invalid_octets = decimal_to_octets(invalid_ip)
    validate_ip(invalid_octets)
except ValueError as e:
    print(f"Validation failed: {e}")



# 4. Implement a function that determines whether 2 ipv4 addresses are equal
def compare_ip(ip_address1:str, ip_address2:str):
    ip1_octets = decimal_to_octets(ip_address1)
    validate_ip(ip1_octets)

    ip2_octets = decimal_to_octets(ip_address2)
    validate_ip(ip2_octets)

    if ip1_octets == ip2_octets:
        print(f"ip addresses are same: {ip_address1}, {ip_address2}")
    else:
        print(f"ip addresses are different: {ip_address1}, {ip_address2}")


compare_ip("192.168.1.1", "192.168.1.1")
compare_ip("192.168.1.1", "192.168.1.2")


