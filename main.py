from simulator.topology import Topology
from simulator.event_engine import EventEngine
from simulator.packet import Packet

def main():
    
    topo: Topology = Topology("configs/linear_topology.yaml")
    
    event: EventEngine = EventEngine()
    
    packets = []
    for src_node in topo.nodes.values():
        for dest_node in topo.nodes.values():
            if src_node == dest_node:
                continue

            pkt = Packet(src_node.name, dest_node.name)
            packets.append(pkt)
            src_node.send_packet(event, pkt)
    
    event.run()
    
    for pkt in packets:
        print(f"Packet {pkt.id} ({pkt.src} -> {pkt.dst}):")
        for timestamp in pkt.timestamps:
            print(timestamp)

if __name__ == "__main__":
    main()
