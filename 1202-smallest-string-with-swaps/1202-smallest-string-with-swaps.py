from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n
        
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]] 
                x = parent[x]
            return x
            
        def union(x: int, y: int) -> None:
            rx, ry = find(x), find(y)
            if rx == ry:
                return
            if rank[rx] < rank[ry]:
                parent[rx] = ry
            elif rank[rx] > rank[ry]:
                parent[ry] = rx
            else:
                parent[ry] = rx
                rank[rx] += 1
                
        for a, b in pairs:
            union(a, b)
            
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)
            
        res = list(s)
        for indices in components.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch
                
        return "".join(res)