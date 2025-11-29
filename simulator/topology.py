import yaml
import networkx as nx
from simulator.routing import createRoutingTable
from simulator.link import Link
from simulator.node import Host, Router

class Topology:

    def __init__(self, configPath: str):
        self.nodes = {}
        self.links = []
        self.load(configPath)
        self.graph = nx.Graph()
        self.makeGraph()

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

    def makeGraph(self):

        # making a graph

        for vertex in self.nodes.values():
            
            self.graph.add_node(
                vertex.name, 
                type = vertex.__class__.__name__, 
                ip = vertex.ip)
            
        for edge in self.links:
            
            self.graph.add_edge(
                edge.node_a.name,
                edge.node_b.name,
                bandwidth = edge.bandwidth,
                delay = edge.delay_ms)
            
        routing_table = createRoutingTable(self.graph)

        for vertex in self.nodes.values():
            vertex.routing_table = routing_table[vertex.name] 