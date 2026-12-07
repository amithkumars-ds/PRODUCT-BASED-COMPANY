# A switch is a networking device that connects multiple devices within a local area network (LAN).

# Its primary job is to receive Ethernet frames and forward them to the appropriate destination using 
# MAC addresses.

# Unlike a hub, which repeats incoming signals to all ports, a switch can selectively forward frames.

class Switch:
    def __init__(self):
        self.mac_table = {}

    def receive_frame(self,
                      source_mac,
                      destination_mac,
                      incoming_port):
        self.mac_table[source_mac] = incoming_port

        if destination_mac in self.mac_table:
            outgoing_port = self.mac_table[destination_mac]
            if outgoing_port == incoming_port:
                print("Destination is on incoming port. Filter frame.")
            else:
                print(f"Forward frame to port {outgoing_port}")

        else:
            print("Unknown destination. Flood frame.")

    def show_table(self):
        print(self.mac_table)




if __name__ == "__main__":
    switch = Switch()
    switch.receive_frame(
            "AA:AA:AA:AA:AA:01",
            "BB:BB:BB:BB:BB:02",
            1
            )

    switch.receive_frame(
            "BB:BB:BB:BB:BB:02",
            "AA:AA:AA:AA:AA:01",
            2
            )


    switch.show_table()
