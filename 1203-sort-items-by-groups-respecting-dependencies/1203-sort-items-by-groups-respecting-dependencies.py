from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
                
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        
        group_graph = [[] for _ in range(group_id)]
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
                    
        def topo_sort(graph: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(node for node, deg in enumerate(indegree) if deg == 0)
            order = []
            while queue:
                u = queue.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(graph) else []
            
        item_order = topo_sort(item_graph, item_indegree)
        if not item_order:
            return []
            
        group_order = topo_sort(group_graph, group_indegree)
        if not group_order:
            return []
            
        grouped_items = [[] for _ in range(group_id)]
        for item in item_order:
            grouped_items[group[item]].append(item)
            
        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])
            
        return result