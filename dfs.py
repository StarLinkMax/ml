graph={
   "S":["A","B"],
   "B":["I","J"],
   "A":["k","L"],
    "I":[],
    "J":[],
    "k":[],
    "L":[],
    
}
def dfs(graph,node,visited=None):
    if visited is None:
        visited=set()
    if node not in visited:
        print(node, end=" ")   # Print node
        visited.add(node)
    for neighbour in graph.get(node,[]):
        dfs(graph,neighbour,visited)
print("Dfs Traversal:")
dfs(graph,"S")
