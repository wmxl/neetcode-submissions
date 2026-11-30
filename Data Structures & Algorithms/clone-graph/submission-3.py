"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        i = 1
        d = {}
        copy_node = Node(node.val, None)
        d[node] = copy_node
        q = deque([node])
        while q:
            node = q.popleft()
            for nei in node.neighbors:
                if nei in d:
                    copy_nei = d[nei]
                else:
                    q.append(nei)
                    copy_nei = Node(nei.val, None)
                    d[nei] = copy_nei
                d[node].neighbors.append(copy_nei)

        return copy_node
