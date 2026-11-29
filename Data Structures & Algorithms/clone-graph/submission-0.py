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
        d[node.val] = copy_node
        q = deque([node])
        while q:
            node = q.popleft()
            for nei in node.neighbors:
                if nei.val in d:
                    copy_nei = d[nei.val]
                else:
                    q.append(nei)
                    copy_nei = Node(nei.val, None)
                    d[nei.val] = copy_nei
                d[node.val].neighbors.append(copy_nei)

        print(node)

        return copy_node
