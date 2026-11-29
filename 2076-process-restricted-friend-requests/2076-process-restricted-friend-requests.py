class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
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
                
        result = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            
            if root_u == root_v:
                result.append(True)
                continue
                
            can_connect = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == root_u and ry == root_v) or (rx == root_v and ry == root_u):
                    can_connect = False
                    break
                    
            if can_connect:
                union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)
                
        return result