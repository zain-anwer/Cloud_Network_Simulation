from simulator.node import Node

class Link:
    def __init__(self,node_a : Node, node_b : Node, bandwidth : int , delay_ms : int):
        self.node_a = node_a
        self.node_b = node_b
        self.bandwidth = bandwidth
        self.delay_ms = delay_ms

        # for routing outgoing interface and ingoing interface queueing logic
        self.queue = []

    def other_end(self,node_x : Node):
        if node_x is self.node_a:
            return self.node_b
        elif node_x is self.node_b:
            return self.node_a
        else: 
            raise ValueError("NODE NOT FOUND")
        