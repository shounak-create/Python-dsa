#undirected graph

class graph:
    def __init__(self):
        self.adj_list = {}

    def add_node(self,node):
        if node not in self.adj_list:
            self.adj_list[node]=[]

    def add_edge(self,u,v):
        self.add_node(u)
        self.add_node(v)

        self.add_list[u].append(v)
        self.adj_list[v].append(u)


    def remove_edge(self,u,v):
        