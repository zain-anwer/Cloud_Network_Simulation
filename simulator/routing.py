import networkx as nx;

def createRoutingTable (G):
    routing_table : dict = {}

    for node in G.nodes():
        
        paths : dict = dict(nx.single_source_shortest_path(G,node))

        #initializing a dictionary under the original dictionary for every node

        routing_table[node] = {}

        # the items() function returns the key value pairs as tuples

        for dest, path in paths.items():
            
            if node == dest:
                continue
            
            routing_table[node][dest] = path[1]



    return routing_table