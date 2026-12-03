class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        in_degree = defaultdict(int)
        to_list = defaultdict(list)
        d = {}
        for prerequisity in prerequisites:
            to = prerequisity[0]
            fr = prerequisity[1]
            d[to] = d[fr] = 1
            in_degree[to] += 1
            to_list[fr].append(to) 
            
        d0 = set()
        for fr in to_list:
            if fr not in in_degree:
                d0.add(fr)
        ans = []
        while d0:
            nd0 = set()
            for key in d0:
                for course in to_list[key]:
                    in_degree[course] -= 1
                    if in_degree[course] == 0:
                        nd0.add(course)
                ans.append(key)
            d0 = nd0
        print(ans)
        for i in range(numCourses):
            if i not in d:
                ans.append(i)
        for key in in_degree:
            if in_degree[key] > 0:
                return []

        return ans

            


