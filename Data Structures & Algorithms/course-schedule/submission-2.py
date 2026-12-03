class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if len(prerequisites) == 0: return True

        out_degree = defaultdict(int)
        from_list = defaultdict(list)
        d0 = defaultdict(list)
        for prerequisity in prerequisites:
            fr = prerequisity[0]
            to = prerequisity[1]
            out_degree[fr] += 1
            from_list[to].append(fr) 
            d0.pop(fr, None)

            if to not in out_degree:
                d0[to].append(fr)
        
        if len(d0) == 0: return False
        
        while d0:
            nd0 = defaultdict(list)
            for key in d0:
                for course in d0[key]:
                    out_degree[course] -= 1
                    if out_degree[course] == 0:
                        nd0[course] = from_list[course]
            d0 = nd0

        for key in out_degree:
            if out_degree[key] > 0:
                return False
        return True

            


