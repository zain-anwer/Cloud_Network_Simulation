class Packet:
    def __init__(self,src:str,dst:str,size:int = 1024, id:int = None):
        self.src = src
        self.dst = dst
        self.size = size
        self.id = id
        # dictionary to get timestamps for created created, transmitted, delivered etc.
        self.timestamps:dict = {}

    