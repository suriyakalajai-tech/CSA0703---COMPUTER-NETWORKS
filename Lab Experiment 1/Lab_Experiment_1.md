# Lab Experiment 1 – LAN Connectivity Using a Hub and a Switch

## Aim
To build a small Local Area Network (LAN) in Cisco Packet Tracer using a hub and a switch, assign IPv4 addresses to four PCs, test connectivity with the `ping` command, and inspect the switch's MAC address table.

## Software and Devices Required
- Cisco Packet Tracer
- 4 PCs
- 1 Hub-PT (Hub0)
- 1 Cisco 2950-24 switch (Switch0)
- Copper straight-through Ethernet cables

## Network Topology
Two PCs connect to Hub0. Hub0 connects to Switch0, and the other two PCs connect directly to Switch0.

![Cisco Packet Tracer LAN topology](images/topology.jpg)

## IP Address Configuration
Configure the PCs with static IPv4 addresses in the same subnet.

| PC | IPv4 address | Subnet mask |
|---|---|---|
| PC0 | 192.168.1.10 | 255.255.255.0 |
| PC1 | 192.168.1.11 | 255.255.255.0 |
| PC2 | 192.168.1.12 | 255.255.255.0 |
| PC3 | 192.168.1.13 | 255.255.255.0 |

The default gateway can remain `0.0.0.0` because all devices are in the same local subnet and no router is used.

## Procedure
1. Open Cisco Packet Tracer and select the **Logical** workspace.
2. Place four **PC-PT** devices, one **Hub-PT**, and one **2950-24** switch.
3. Choose **Copper Straight-Through** from the Connections panel.
4. Connect two PCs to the hub. Connect the hub to the switch.
5. Connect the remaining two PCs directly to the switch.
6. Open each PC, choose **Desktop → IP Configuration**, select **Static**, and enter the IPv4 address and subnet mask from the table.
7. Wait until the link indicators turn green.
8. Open a PC's **Desktop → Command Prompt** and ping the other PCs. For example:
   ```text
   ping 192.168.1.11
   ping 192.168.1.12
   ping 192.168.1.13
   ```
9. Open Switch0, select **CLI**, press Enter, and enter:
   ```text
   enable
   show mac address-table dynamic
   ```
10. Inspect the dynamically learned MAC addresses and the switch ports listed in the output.

## Ping Test – Actual Output
The captured test shows successful replies from the destination PCs. The statistics show four packets sent, four received, and zero packet loss for each completed ping test.

![Successful ping test output from Cisco Packet Tracer](images/ping-test.webp)

## Switch MAC Address Table – Actual Output
The switch dynamically learned MAC addresses from the connected PCs. Entries associated with devices behind the hub appear on the hub-facing switch port; directly connected PCs appear on their respective switch ports.

![Actual switch MAC address table output](images/mac-address-table.webp)

## Result
The LAN was created successfully in Cisco Packet Tracer. IPv4 addresses were configured, connectivity was verified using ping, and the switch's dynamic MAC address table was displayed successfully.
