class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = {
        }
        for course, prereq in prerequisites:
            if course in courses:
                courses[course].append(prereq)
            else:
                courses[course] = [prereq]
            if prereq not in courses:
                courses[prereq] = []
        path = set()
        seen = set()
        def dfs(course):
            if course in seen:
                return True
            if course in path:
                return False
            path.add(course)
            for p in courses[course]:
                if not dfs(p):
                    return False
            path.remove(course)
            seen.add(course)
            return True
            
        for course in courses:
            if course not in seen:
                    if not dfs(course):
                        return False
        return True