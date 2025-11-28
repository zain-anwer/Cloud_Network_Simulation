import networkx as nx;

from simulator.node import Host, Router, Node;
from simulator.topology import Topology;


# Topology -> Graph

def makeGraph(topo : Topology):

   G = nx.Graph()

   for vertex in topo.nodes.values():
      
      G.add_node(
        vertex.name, 
        type = vertex.__class__.__name__, 
        ip = vertex.ip)
      
   for edge in topo.links:
      
      G.add_edge(
        edge.node_a.name,
        edge.node_b.name,
        bandwidth = edge.bandwidth,
        delay = edge.delay_ms)
    
   
   return G;