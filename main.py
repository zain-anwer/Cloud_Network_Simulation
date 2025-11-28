"""
Cloud Network Simulation - Main Demo Script

This script demonstrates basic topology loading and routing table generation.
For full simulation experiments, use: python3 run_experiments.py
"""
from simulator.topology import Topology
from visualizations.graph import makeGraph
from simulator.routing import createRoutingTable


def main():
    """Demo: Load topology and generate routing table"""
    print("=" * 60)
    print("Cloud Network Simulation - Basic Demo")
    print("=" * 60)
    
    # Load topology
    topo_instance = Topology("configs/linear_topology.yaml")
    print(f"\nLoaded topology: {len(topo_instance.nodes)} nodes, {len(topo_instance.links)} links")
    
    # Create graph representation
    G = makeGraph(topo_instance)
    print(f"Created NetworkX graph with {G.number_of_nodes()} nodes and {G.number_of_edges()} edges")
    
    # Generate routing table
    routing_table = createRoutingTable(G)
    print("\nRouting Table:")
    print("-" * 60)
    for source, routes in routing_table.items():
        print(f"{source}:")
        for dest, next_hop in routes.items():
            print(f"  -> {dest}: via {next_hop}")
    
    print("\n" + "=" * 60)
    print("For full simulation experiments, run: python3 run_experiments.py")
    print("=" * 60)


if __name__ == "__main__":
    main()    