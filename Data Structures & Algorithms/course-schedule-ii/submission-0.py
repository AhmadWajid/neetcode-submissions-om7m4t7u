class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        courses = {

        }
        for i in range(numCourses):
            courses[i] = []
        for c, p in prerequisites:
            courses[c].append(p)
        result = []
        path = set()
        seen = set()
        def dfs(course):
            if course in path:
                return False
            if course in seen:
                return True
            path.add(course)
            for p in courses[course]:
                if not dfs(p):
                    return False
            path.remove(course)
            seen.add(course)
            result.append(course)
            return True
        for course in courses:
            if course not in seen:
                if not dfs(course):
                    return []
        return result

