"""Check the claimed upper bound directly from the 12 positive edge lengths."""
from itertools import combinations

edges = [(1,0,13),(2,1,15),(3,2,36),(4,3,6),(5,4,2),(1,8,3),
         (3,7,4),(6,12,9),(8,9,11),(9,10,20),(2,11,38),(8,12,21)]
adj = [[] for _ in range(13)]
for a,b,w in edges:
    assert w>0 and a!=b
    adj[a].append((b,w))
    adj[b].append((a,w))
metric = []
for start in range(13):
    distances = {start:0}
    pending = [start]
    while pending:
        a = pending.pop()
        for b,w in adj[a]:
            if b not in distances:
                distances[b] = distances[a]+w
                pending.append(b)
    assert len(distances)==13
    metric.append(distances)

# A connected graph with 13 vertices and 12 edges is a tree.
values = [metric[a][b] for a,b in combinations(range(13),2)]
assert len(set(values))==78 and max(values)==93
print("Diameter 93; missing distances", sorted(set(range(1,94))-set(values)))
