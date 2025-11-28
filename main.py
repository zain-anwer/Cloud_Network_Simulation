from simulator.topology import Topology
from visualizations.graph import makeGraph
from simulator.routing import createRoutingTable


print("Hello")
topoInstance : Topology = Topology("configs/linear_topology.yaml")
G = makeGraph(topoInstance)
routing_table = createRoutingTable(G)
print(routing_table)    