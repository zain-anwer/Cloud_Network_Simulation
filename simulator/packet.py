class Packet:
    def __init__(self, src: str, dst: str, size: int = 1024, packet_id: int = None):
        self.src = src
        self.dst = dst
        self.size = size  # in bytes
        self.id = packet_id
        # Dictionary to track timestamps: created, transmitted, delivered, etc.
        self.timestamps: dict = {}
        self.current_node = src
        self.path = [src]  # Track the path taken
        
    def add_timestamp(self, event: str, time: float):
        """Add a timestamp for a specific event"""
        self.timestamps[event] = time
        
    def get_latency(self) -> float:
        """Calculate total latency from creation to delivery"""
        if 'created' in self.timestamps and 'delivered' in self.timestamps:
            return self.timestamps['delivered'] - self.timestamps['created']
        return 0.0
        
    def __repr__(self):
        return f"Packet(id={self.id}, src={self.src}, dst={self.dst}, size={self.size})"
    