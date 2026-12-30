# Lab Experiment 1 – Network Connectivity Using Hub and Switch

## Aim
To construct a small LAN using a hub and a switch in Cisco Packet Tracer, configure IPv4 addresses on four PCs, verify connectivity using the `ping` command, and view the switch MAC address table.

## Software and Devices Required
- Cisco Packet Tracer
- 4 PCs (PC0, PC1, PC2 and PC3)
- 1 Hub-PT (Hub0)
- 1 Cisco 2950-24 switch (Switch0)
- Copper Ethernet cables

## Network Topology
Two PCs are connected to Hub0. The hub is connected to Switch0, and the remaining two PCs are connected directly to Switch0.

![Cisco Packet Tracer network topology](topology.jpg)

## IP Address Configuration

| Device | IPv4 address | Subnet mask |
|---|---|---|
| PC0 | 192.168.1.10 | 255.255.255.0 |
| PC1 | 192.168.1.11 | 255.255.255.0 |
| PC2 | 192.168.1.12 | 255.255.255.0 |
| PC3 | 192.168.1.13 | 255.255.255.0 |

The default gateway is left as `0.0.0.0` because all four PCs communicate within the same local network and no router is used.

## Procedure
1. Place four PCs, one Hub-PT and one 2950-24 switch in the Logical workspace.
2. Connect PC0 and PC1 to Hub0 using copper straight-through cables.
3. Connect Hub0 to Switch0 using a copper straight-through cable.
4. Connect PC2 and PC3 directly to Switch0 using copper straight-through cables.
5. On each PC, open **Desktop → IP Configuration**, select **Static**, and assign the IP address and subnet mask shown above.
6. On PC0, open **Desktop → Command Prompt** and test the other PCs:
   ```text
   ping 192.168.1.11
   ping 192.168.1.12
   ping 192.168.1.13
   ```
7. On Switch0, open **CLI**, press Enter, and run:
   ```text
   enable
   show mac address-table
   ```

## Ping Test Output
The ping tests from PC0 to PC1, PC2 and PC3 each received four replies with zero packet loss.

![Successful ping test output](ping-test.jpg)

## MAC Address Table Output
The switch learned four dynamic MAC address entries: two through Fa0/1 (the hub connection), one through Fa0/2, and one through Fa0/3.

![Switch MAC address table](mac-address-table.jpg)

## Result
The LAN was configured successfully in Cisco Packet Tracer. Connectivity between the PCs was verified using ping, and the switch dynamically learned the connected devices' MAC addresses.
