class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if len(prerequisites) == 0: return True

        in_degree = defaultdict(int)
        to_list = defaultdict(list)
        al = set()
        for prerequisity in prerequisites:
            to = prerequisity[0]
            fr = prerequisity[1]
            al.add(to)
            al.add(fr)
            in_degree[to] += 1
            to_list[fr].append(to) 
            
        d0 = set()
        for p in al:
            if p not in in_degree:
                d0.add(p)
                
        if len(d0) == 0: return False
        
        while d0:
            nd0 = set()
            for key in d0:
                for course in to_list[key]:
                    in_degree[course] -= 1
                    if in_degree[course] == 0:
                        nd0.add(course)
            d0 = nd0

        for key in in_degree:
            if in_degree[key] > 0:
                return False
        return True

            


