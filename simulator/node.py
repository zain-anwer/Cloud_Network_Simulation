class Node:
    def __init__(self,name:str,type:str):
        self.name = name
        self.type = type
        self.links = []

class Host(Node):
    def __init__(self,name:str,ip:str):
        super().__init__(name,"Host")
        self.ip = ip

class Switch(Node):
    pass

class Router(Node):
     def __init__(self,name:str,ip:str):
        super().__init__(name,"Router")
        self.ip = ip
