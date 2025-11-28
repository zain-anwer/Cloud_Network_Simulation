import matplotlib.pyplot as plt
import networkx as nx
import json
import os
from simulator.topology import Topology
from visualizations.graph import makeGraph


def plot_packet_flow(topology: Topology, json_path: str = "outputs/logs/packet_flow.json",
                     output_path: str = "outputs/plots/packet_flow.png"):
    """Visualize packet flows on the network topology"""
    if not os.path.exists(json_path):
        print(f"Warning: {json_path} not found")
        return
        
    with open(json_path, 'r') as f:
        packet_flows = json.load(f)
        
    if not packet_flows:
        print("No packet flow data to plot")
        return
        
    G = makeGraph(topology)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Use spring layout for better visualization
    pos = nx.spring_layout(G, k=2, iterations=50)
    
    # Draw network topology
    node_colors = []
    for node in G.nodes():
        node_type = G.nodes[node].get('type', 'Unknown')
        if node_type == 'Host':
            node_colors.append('lightblue')
        elif node_type == 'Router':
            node_colors.append('lightgreen')
        else:
            node_colors.append('lightgray')
            
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1000, ax=ax, alpha=0.9)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8)
    
    # Draw edges with bandwidth as edge width
    edge_widths = []
    for u, v in G.edges():
        bandwidth = G[u][v].get('bandwidth', 100)
        edge_widths.append(bandwidth / 100)  # Scale for visualization
        
    nx.draw_networkx_edges(G, pos, width=edge_widths, 
                          alpha=0.6, edge_color='gray', ax=ax)
    
    # Draw packet paths (sample first few packets)
    colors = plt.cm.tab10(range(min(10, len(packet_flows))))
    for idx, packet in enumerate(packet_flows[:10]):  # Show first 10 packets
        path = packet['path']
        if len(path) > 1:
            path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
            nx.draw_networkx_edges(G, pos, edgelist=path_edges,
                                  edge_color=colors[idx % len(colors)],
                                  width=2, alpha=0.5, style='dashed', ax=ax)
    
    ax.set_title("Network Topology with Packet Flow Paths", fontsize=14, fontweight='bold')
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"Packet flow plot saved to {output_path}")
    plt.close()


if __name__ == "__main__":
    from simulator.topology import Topology
    topo = Topology("configs/linear_topology.yaml")
    plot_packet_flow(topo)

