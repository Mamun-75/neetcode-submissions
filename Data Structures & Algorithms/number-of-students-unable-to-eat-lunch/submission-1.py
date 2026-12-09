from collections import deque
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        s = deque(students)
        sw = deque(sandwiches)
        skipped = 0
        while sw and skipped<len(s):
            if s[0] == sw[0]:
                s.popleft()
                sw.popleft()
                skipped = 0
            else:
                s.append(s.popleft())
                skipped +=1
        
        return len(s)

        