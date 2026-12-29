"""Logical campus topology connectivity simulator (not Cisco Packet Tracer).
Uses an undirected graph and breadth-first search to test path availability.
"""
from collections import deque


def connected(graph, source, destination):
    if source not in graph or destination not in graph:
        return False
    seen = {source}
    queue = deque([source])
    while queue:
        node = queue.popleft()
        if node == destination:
            return True
        for neighbour in graph[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
    return False


def remove_link(graph, a, b):
    graph[a].remove(b)
    graph[b].remove(a)


def add_link(graph, a, b):
    graph.setdefault(a, set()).add(b)
    graph.setdefault(b, set()).add(a)


def star_topology():
    graph = {"SW-LAB": set()}
    for host in ("PC1", "PC2", "PC3", "PC4", "PRINTER"):
        add_link(graph, "SW-LAB", host)
    return graph


def campus_tree():
    graph = {"CORE": set()}
    for building in ("ADMIN-DIST", "ENG-DIST", "LIB-DIST", "DLC-DIST", "HOSTEL-DIST", "DC-DIST"):
        add_link(graph, "CORE", building)
    for switch, hosts in {
        "ADMIN-DIST": ("ADMIN-PC",),
        "ENG-DIST": ("LAB-PC",),
        "LIB-DIST": ("LIB-PC", "LIB-AP"),
        "DLC-DIST": ("DLC-PC", "DLC-AP"),
        "HOSTEL-DIST": ("HOSTEL-AP",),
        "DC-DIST": ("FILE-SERVER", "DNS-SERVER"),
    }.items():
        for host in hosts:
            add_link(graph, switch, host)
    return graph


def run():
    print("CAMPUS LOGICAL TOPOLOGY SIMULATION — NOT PACKET TRACER")
    star = star_topology()
    print("Star: PC1 to PRINTER:", connected(star, "PC1", "PRINTER"))
    remove_link(star, "SW-LAB", "PC1")
    print("After PC1 cable failure: PC1 to PRINTER:", connected(star, "PC1", "PRINTER"))
    print("After PC1 cable failure: PC2 to PRINTER:", connected(star, "PC2", "PRINTER"))
    campus = campus_tree()
    print("Campus tree: ADMIN-PC to FILE-SERVER:", connected(campus, "ADMIN-PC", "FILE-SERVER"))
    remove_link(campus, "CORE", "LIB-DIST")
    print("After single library uplink failure: LIB-PC to FILE-SERVER:", connected(campus, "LIB-PC", "FILE-SERVER"))
    print("After single library uplink failure: ADMIN-PC to FILE-SERVER:", connected(campus, "ADMIN-PC", "FILE-SERVER"))


if __name__ == "__main__":
    run()
