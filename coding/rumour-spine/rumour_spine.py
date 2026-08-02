class Node:
    def __init__(self):
        self.outgoing_edges: list['Edge'] = list()
        self.incoming_edges: list['Edge'] = list()
        self.visited = False
        self.active_edge = None

class Edge:
    def __init__(self, u: Node, v: Node):
        self.u = u
        self.v = v

class Graph:
    def __init__(self, num_nodes):
        self.nodes = list(Node() for _ in range(num_nodes))

    def add_edge(self, u: int, v: int):
        u_node = self.nodes[u]
        v_node = self.nodes[v]
        new_edge = Edge(u_node, v_node)
        u_node.outgoing_edges.append(new_edge)
        v_node.incoming_edges.append(new_edge)

num_nodes, num_edges, source, sink = map(int, input().split())

graph = Graph(num_nodes)
for _ in range(num_edges):
    u, v = map(int, input().split())
    graph.add_edge(u, v)

source_node = graph.nodes[source]
sink_node = graph.nodes[sink]

def find_augmenting_path(source_node: Node, sink_node: Node):
    # breadcrumbs (prev_node, edge, direction)
    parent_map: dict = {source_node: (None, None, 0)}

    travel_queue = [source_node]
    tqp = 0

    while tqp < len(travel_queue):
        curr_node = travel_queue[tqp]
        tqp += 1

        if curr_node == sink_node:
            return parent_map

        # move forward to introduce flow
        if not curr_node.visited:
            for edge in curr_node.outgoing_edges:
                next_node = edge.v
                if next_node not in parent_map:
                    parent_map[next_node] = (curr_node, edge, 1)
                    travel_queue.append(next_node)

        # move backward to cancel flow
        if curr_node.visited:
            active_edge = curr_node.active_edge
            prev_node = active_edge.u
            if prev_node not in parent_map:
                parent_map[prev_node] = (curr_node, active_edge, -1)
                travel_queue.append(prev_node)

    return None

max_vertex_flow = 0

while True:
    parent_map = find_augmenting_path(source_node, sink_node)
    if not parent_map:
        break

    max_vertex_flow += 1

    # augment flow
    curr_node = sink_node
    while curr_node != source_node:
        prev_node, edge, direction = parent_map[curr_node]

        if direction == 1:
            if curr_node != sink:
                curr_node.visited = True
                curr_node.active_edge = edge
        elif direction == -1:
            curr_node.visited = False
            curr_node.active_edge = None

        curr_node = prev_node

print(max_vertex_flow)
