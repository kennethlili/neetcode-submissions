"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

'''
node 1 to n and n is the total number of the nodes in the graph
value == n
given the first node and 1 as the value
copy the graph

'''

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        lookup = {}
        if not node:
            return None
        def helper(node):
            if node.val in lookup:
                return lookup[node.val]
            
            copy = Node(node.val)
            lookup[node.val] = copy
            for n in node.neighbors:
                copy.neighbors.append(helper(n))
            return copy
        
        helper(node)
        return lookup[1]
