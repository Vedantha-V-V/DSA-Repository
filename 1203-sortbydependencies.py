"""Return sorted items group based on the value in list group and also making sure that the values 
   in beforeItems come before that value"""
from collections import deque

class Solution:
    def sortItems(self,n:int,m:int,group:list[int],beforeItems:list[list[int]])->list[int]:
        def topological_sort(degree:list,graph:list[list],nodes:list[int])->list:
            queue = deque(node for node in nodes if degree[node]==0)
            sorted_res = []
            while queue:
                curr = queue.popleft()
                sorted_res.append(curr)
                for neighbor in graph[curr]:
                    degree[neighbor]-=1
                    if degree[neighbor]==0:
                        queue.append(neighbor)
            return sorted_res if len(sorted_res)==len(nodes) else []

        idx = m
        grouping = [[] for _ in range(n+m)]

        for item,grp in enumerate(group):
            if grp == -1:
                group[item] = idx
                idx += 1
            grouping[group[item]].append(item)

        item_degree = [0]*n
        item_graph = [[] for _ in range(n)]
        group_degree = [0]*(n+m)
        group_graph = [[] for _ in range(n+m)]

        for item,grp in enumerate(group):
            for pre_item in beforeItems[item]:
                pre_grp = group[pre_item]
                if pre_grp == grp:
                    item_degree[item]+=1
                    item_graph[pre_item].append(item)
                else:
                    group_degree[grp]+=1
                    group_graph[pre_grp].append(grp)

        sorted_groups = topological_sort(group_degree,group_graph,list(range(n+m)))
        if not sorted_groups:
            return []

        result = []
        for grp in sorted_groups:
            items = grouping[grp]
            sorted_items = topological_sort(item_degree,item_graph,items)
            if len(items)!=len(sorted_items):
                return []
            result.extend(sorted_items)
        return result

if __name__ == "__main__":
    solution = Solution()
    print(solution.sortItems(8,2,[-1,-1,1,0,0,1,0,-1],[[],[6],[5],[6],[3,6],[],[],[]]))