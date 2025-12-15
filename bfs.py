graph={
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':['G'],
    'F':[],
    'G':[]
}

start = 'A'
goal = 'G'

def bfs_goal(graph,start,goal):
    visited=[]
    queue=[[start]]

    while queue:
        path=queue.pop(0)
        node=path[-1]

        if node not in visited:
            visited.append(node)

            if node==goal:
                return path

            for neighbor in graph[node]:
                new_path=list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    
    return "Goal not Reachable"