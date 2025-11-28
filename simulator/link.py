class Link:
    def __init__(self,node_a,node_b,bandwidth,delay_ms):
        self.node_a = node_a
        self.node_b = node_b
        self.bandwidth = bandwidth
        self.delay_ms = delay_ms
        self.queue = []
        