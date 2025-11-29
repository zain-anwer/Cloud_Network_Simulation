class Packet:

    auto_id = 0

    def __init__(self,src:str,dst:str,size:int = 1024, id:int = None):
        self.src = src
        self.dst = dst
        self.size = size
        if id is None:
            id = Packet.auto_id
            Packet.auto_id += 1
        self.id = id
        
        # dictionary to get timestamps for created created, transmitted, delivered etc.
        self.timestamps : dict = {}

    def mark(self,event : str,time : float):
        self.timestamps[event] = time