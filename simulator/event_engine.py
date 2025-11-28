import heapq
from typing import List, Dict, Callable
from simulator.packet import Packet
from simulator.topology import Topology
from simulator.routing import createRoutingTable
from visualizations.graph import makeGraph


class Event:
    """Represents a discrete event in the simulation"""
    def __init__(self, time: float, event_type: str, packet: Packet = None, 
                 node: str = None, link=None, handler: Callable = None):
        self.time = time
        self.event_type = event_type  # 'packet_created', 'packet_transmit', 'packet_arrive', 'packet_deliver'
        self.packet = packet
        self.node = node
        self.link = link
        self.handler = handler
        
    def __lt__(self, other):
        """For priority queue ordering by time"""
        return self.time < other.time
        
    def __repr__(self):
        return f"Event(time={self.time:.3f}, type={self.event_type}, packet={self.packet})"


class EventEngine:
    """Event-driven simulation engine for packet transmission"""
    
    def __init__(self, topology: Topology):
        self.topology = topology
        self.current_time = 0.0
        self.event_queue = []  # Priority queue (min-heap)
        self.packets = []  # Track all packets
        self.routing_table = None
        self._initialize_routing()
        
    def _initialize_routing(self):
        """Initialize routing table from topology"""
        G = makeGraph(self.topology)
        self.routing_table = createRoutingTable(G)
        
    def schedule_event(self, event: Event):
        """Schedule an event for future execution"""
        heapq.heappush(self.event_queue, event)
        
    def run(self, max_time: float = 1000.0):
        """Run the simulation until max_time or no more events"""
        while self.event_queue and self.current_time < max_time:
            event = heapq.heappop(self.event_queue)
            self.current_time = event.time
            
            if event.handler:
                event.handler(event)
            else:
                self._handle_event(event)
                
    def _handle_event(self, event: Event):
        """Handle different types of events"""
        if event.event_type == 'packet_created':
            self._handle_packet_created(event)
        elif event.event_type == 'packet_transmit':
            self._handle_packet_transmit(event)
        elif event.event_type == 'packet_arrive':
            self._handle_packet_arrive(event)
        elif event.event_type == 'packet_deliver':
            self._handle_packet_deliver(event)
            
    def _handle_packet_created(self, event: Event):
        """Handle packet creation at source host"""
        packet = event.packet
        packet.add_timestamp('created', self.current_time)
        packet.current_node = event.node
        
        # Schedule transmission from source node
        self.schedule_event(Event(
            time=self.current_time,
            event_type='packet_transmit',
            packet=packet,
            node=event.node
        ))
        
    def _handle_packet_transmit(self, event: Event):
        """Handle packet transmission from a node"""
        packet = event.packet
        current_node_name = packet.current_node
        
        # Check if packet has reached destination
        if current_node_name == packet.dst:
            self.schedule_event(Event(
                time=self.current_time,
                event_type='packet_deliver',
                packet=packet,
                node=current_node_name
            ))
            return
            
        # Get next hop from routing table
        if current_node_name not in self.routing_table:
            return
            
        if packet.dst not in self.routing_table[current_node_name]:
            return
            
        next_hop = self.routing_table[current_node_name][packet.dst]
        
        # Find the link to the next hop
        current_node = self.topology.nodes[current_node_name]
        target_node = self.topology.nodes[next_hop]
        
        link = None
        for l in current_node.links:
            if (l.node_a == target_node or l.node_b == target_node):
                link = l
                break
                
        if link is None:
            return
            
        # Calculate transmission time based on bandwidth
        # bandwidth is in Mbps, size is in bytes
        transmission_time = (packet.size * 8) / (link.bandwidth * 1e6)  # Convert to seconds
        
        # Add packet to link queue
        link.queue.append((self.current_time + transmission_time, packet))
        
        # Schedule packet arrival at next hop
        arrival_time = self.current_time + transmission_time + (link.delay_ms / 1000.0)
        packet.path.append(next_hop)
        packet.current_node = next_hop
        
        self.schedule_event(Event(
            time=arrival_time,
            event_type='packet_arrive',
            packet=packet,
            node=next_hop,
            link=link
        ))
        
    def _handle_packet_arrive(self, event: Event):
        """Handle packet arrival at a node"""
        packet = event.packet
        packet.add_timestamp('arrived', self.current_time)
        
        # Schedule transmission from this node
        self.schedule_event(Event(
            time=self.current_time,
            event_type='packet_transmit',
            packet=packet,
            node=event.node
        ))
        
    def _handle_packet_deliver(self, event: Event):
        """Handle packet delivery to destination"""
        packet = event.packet
        packet.add_timestamp('delivered', self.current_time)
        # Packet delivery is complete
        
    def inject_packet(self, src: str, dst: str, size: int = 1024, 
                     packet_id: int = None, time: float = None):
        """Inject a packet into the simulation"""
        if time is None:
            time = self.current_time
            
        packet = Packet(src, dst, size, packet_id)
        self.packets.append(packet)
        
        self.schedule_event(Event(
            time=time,
            event_type='packet_created',
            packet=packet,
            node=src
        ))
        
    def get_packets(self) -> List[Packet]:
        """Get all packets that have been processed"""
        return self.packets
        
    def get_current_time(self) -> float:
        """Get current simulation time"""
        return self.current_time

