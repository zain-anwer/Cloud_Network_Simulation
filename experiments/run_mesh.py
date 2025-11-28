"""
Experiment runner for mesh topology
"""
from simulator.topology import Topology
from simulator.event_engine import EventEngine
from simulator.logger import Logger
from simulator.congestion import CongestionController
from visualizations.plot_latency import plot_latency
from visualizations.plot_throughput import plot_throughput
from visualizations.plot_flow import plot_packet_flow
import random


def run_mesh_experiment():
    """Run simulation experiment on mesh topology"""
    print("=" * 60)
    print("Running Mesh Topology Experiment")
    print("=" * 60)
    
    # Load topology
    topology = Topology("configs/mesh_topology.yaml")
    print(f"Loaded topology with {len(topology.nodes)} nodes and {len(topology.links)} links")
    
    # Initialize simulation components
    engine = EventEngine(topology)
    logger = Logger("outputs/logs")
    congestion = CongestionController(max_queue_size=5, drop_threshold=0.8)
    
    # Get hosts for packet generation
    hosts = [name for name, node in topology.nodes.items() if node.type == "Host"]
    print(f"Available hosts: {hosts}")
    
    # Generate packets - test multiple paths in mesh
    num_packets = 40
    packet_id = 0
    
    for i in range(num_packets):
        src = random.choice(hosts)
        dst = random.choice([h for h in hosts if h != src])
        size = random.randint(512, 2048)
        injection_time = i * 0.08  # Higher injection rate
        
        engine.inject_packet(src, dst, size, packet_id, injection_time)
        packet_id += 1
        
    print(f"Injected {num_packets} packets into simulation")
    
    # Run simulation
    print("Running simulation...")
    engine.run(max_time=15.0)
    print(f"Simulation completed at time {engine.get_current_time():.3f}s")
    
    # Log all packets
    for packet in engine.get_packets():
        logger.log_packet(packet, engine.get_current_time())
        
    # Calculate throughput
    logger.calculate_throughput(time_window=0.5)
    
    # Export data
    logger.export_all("mesh")
    print("Data exported to outputs/logs/")
    
    # Generate visualizations
    print("Generating visualizations...")
    plot_latency("outputs/logs/mesh_latency.csv", "outputs/plots/mesh_latency_plot.png")
    plot_throughput("outputs/logs/mesh_throughput.csv", "outputs/plots/mesh_throughput_plot.png")
    plot_packet_flow(topology, "outputs/logs/mesh_packet_flow.json", "outputs/plots/mesh_packet_flow.png")
    
    # Print statistics
    delivered_packets = [p for p in engine.get_packets() if 'delivered' in p.timestamps]
    print(f"\nStatistics:")
    print(f"  Total packets: {len(engine.get_packets())}")
    print(f"  Delivered packets: {len(delivered_packets)}")
    if delivered_packets:
        avg_latency = sum(p.get_latency() * 1000 for p in delivered_packets) / len(delivered_packets)
        print(f"  Average latency: {avg_latency:.2f} ms")
    
    print("\nExperiment completed!")
    print("=" * 60)


if __name__ == "__main__":
    run_mesh_experiment()

