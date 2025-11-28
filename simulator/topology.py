import yaml
from simulator.routing import createRoutingTable
from simulator.link import Link
from simulator.node import Host, Router

class Topology:
    def __init__(self, configPath: str):
        self.nodes = {}
        self.links = []
        self.load(configPath)

    def load(self, configPath):
        with open(configPath, "r") as f:
            config = yaml.safe_load(f)

        for node_info in config['nodes']:
            ntype = node_info['type']
            name = node_info['name']
            ip = node_info['ip']

            if ntype == "host":
                node = Host(name, ip)
            elif ntype == "router":
                node = Router(name, ip)
            else:
                raise ValueError(f"Unknown node type {ntype}")

            self.nodes[name] = node

        # ----- Load links -----
        for link_info in config['links']:
            a_name, b_name = link_info['endpoints']
            node_a = self.nodes[a_name]
            node_b = self.nodes[b_name]

            link = Link(
                node_a,
                node_b,
                link_info['bandwidth'],
                link_info['delay']
            )

            self.links.append(link)
            node_a.links.append(link)
            node_b.links.append(link)
