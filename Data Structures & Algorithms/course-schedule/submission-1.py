class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # convert to hash map
        preMap = {course: [] for course in range(numCourses)}
        for course, pre in prerequisites:
            preMap[course].append(pre)

        visited = set()

        def dfs(course):
            if course in visited: # Cycle detected
                return False
            if preMap.get(course) == []:
                return True

            visited.add(course)
            for pre in preMap.get(course):
                if not dfs(pre):
                    return False

            visited.remove(course) # to reset and not mix with other path
            preMap[course] = [] # meaning this dfs(course) is true so when others want to check this course, it returns True immediately without looping again
            return True

        for course in preMap:
            if not dfs(course):
                return False
        return True
        

