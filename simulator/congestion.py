from simulator.link import Link
from simulator.packet import Packet
from typing import Tuple, List


class CongestionController:
    """Simple congestion control mechanism"""
    
    def __init__(self, max_queue_size: int = 10, drop_threshold: float = 0.8):
        """
        Args:
            max_queue_size: Maximum number of packets in queue before dropping
            drop_threshold: Queue utilization threshold (0-1) for dropping packets
        """
        self.max_queue_size = max_queue_size
        self.drop_threshold = drop_threshold
        self.dropped_packets = []
        
    def check_congestion(self, link: Link) -> bool:
        """Check if link is congested"""
        queue_utilization = len(link.queue) / self.max_queue_size
        return queue_utilization >= self.drop_threshold
        
    def should_drop_packet(self, link: Link) -> bool:
        """Determine if a packet should be dropped due to congestion"""
        if len(link.queue) >= self.max_queue_size:
            return True
        return self.check_congestion(link) and len(link.queue) > 0
        
    def drop_packet(self, packet: Packet, link: Link, reason: str = "congestion"):
        """Drop a packet due to congestion"""
        self.dropped_packets.append({
            'packet': packet,
            'link': link,
            'reason': reason,
            'queue_size': len(link.queue)
        })
        
    def get_queue_delay(self, link: Link, packet_size: int) -> float:
        """Calculate additional delay due to queueing"""
        if len(link.queue) == 0:
            return 0.0
            
        # Simple model: delay based on queue length and link bandwidth
        # Each packet in queue adds transmission time
        total_bytes_in_queue = sum(p.size for _, p in link.queue)
        queue_delay = (total_bytes_in_queue * 8) / (link.bandwidth * 1e6)
        return queue_delay
        
    def get_dropped_packets(self) -> List[dict]:
        """Get list of dropped packets"""
        return self.dropped_packets
        
    def get_congestion_stats(self, links: List[Link]) -> dict:
        """Get congestion statistics for all links"""
        stats = {
            'total_dropped': len(self.dropped_packets),
            'link_stats': {}
        }
        
        for link in links:
            queue_size = len(link.queue)
            utilization = queue_size / self.max_queue_size if self.max_queue_size > 0 else 0
            is_congested = self.check_congestion(link)
            
            stats['link_stats'][f"{link.node_a.name}-{link.node_b.name}"] = {
                'queue_size': queue_size,
                'utilization': utilization,
                'is_congested': is_congested,
                'bandwidth': link.bandwidth,
                'delay': link.delay_ms
            }
            
        return stats

