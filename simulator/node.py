from simulator.event_engine import EventEngine

class Node:
    
    def __init__(self,name:str,type:str,ip : str):
        self.name = name
        self.type = type
        self.ip = ip
        self.links = []
        self.routing_table = {}
    
    def receive_packet(self, event, packet, incomingNode : str):

        if (packet.dst == self.name):
            event_message = "Packet arrived at " + self.name + " from " + incomingNode + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            return
        
        else:
            next_hop_name : str = self.routing_table[packet.dst]
            for link in self.links:
                if link.other_end(self).name == next_hop_name:
                    break 
            next_hop = link.other_end(self)
                   
            event_message = "Packet forwarded from " + self.name + " to " + next_hop_name + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            event.schedule(event.time + link.delay_ms,next_hop.receive_packet,(event,packet,self.name))


        

class Host(Node):
    def __init__(self,name:str,ip:str):
        super().__init__(name,"Host",ip)
        self.ip = ip

    def send_packet(self,event,packet):

        if (packet.dst == self.name):
            event_message = "Packet arrived at " + self.name + " from " + self.name + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            return
        
        else:
            next_hop_name : str = self.routing_table[packet.dst]
            for link in self.links:
                if link.other_end(self).name == next_hop_name:
                    break 
            next_hop = link.other_end(self)
                   
            event_message = "Packet sent from " + self.name + " to " + next_hop_name + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            event.schedule(event.time + link.delay_ms,next_hop.receive_packet,(event,packet,self.name))
        

class Switch(Node):
    pass

class Router(Node):
    
    processing_time : int = 2

    def __init__(self,name:str,ip:str):
        super().__init__(name,"Router",ip)

    def send_packet(self,event,packet):

        if (packet.dst == self.name):
            event_message = "Packet arrived at " + self.name + " from " + self.name + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            return
        
        else:
            next_hop_name : str = self.routing_table[packet.dst]
            for link in self.links:
                if link.other_end(self).name == next_hop_name:
                    break 
            next_hop = link.other_end(self)
                   
            event_message = "Packet sent from " + self.name + " to " + next_hop_name + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            event.schedule(event.time + link.delay_ms,next_hop.receive_packet,(event,packet,self.name))
        
    def receive_packet(self,event,packet,incomingNode):

        if (packet.dst == self.name):
            event_message = "Packet arrived at " + self.name + " from " + incomingNode + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            return
        
        else:
            next_hop_name : str = self.routing_table[packet.dst]
            for link in self.links:
                if link.other_end(self).name == next_hop_name:
                    break 
            next_hop = link.other_end(self)
                   
            event_message = "Packet forwarded from " + self.name + " to " + next_hop_name + " at time : " + str(event.time)
            packet.mark(event_message,event.time)
            event.schedule(event.time + Router.processing_time + link.delay_ms,next_hop.receive_packet,(event,packet,self.name))
