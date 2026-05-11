from collections import deque
graph={
    "S":["A","B"],
    "A":["L","N"],
    "B":["P","Q"],
    "L":[],
    "N":[],
    "P":[],
    "Q":[]
}

def bfs(graph,start_node):
    visited={start_node}
    queue=deque([start_node])
    print("bfs traversal")
    
    while queue:
        node=queue.popleft()
        print(node,end="")
        
        for neighbour in graph.get(node,[]):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
                
bfs(graph,"S")
