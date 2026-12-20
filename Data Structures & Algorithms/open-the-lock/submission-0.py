class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadend = set()

        for i in deadends:
            deadend.add(i)
        res = math.inf

        dq = deque()
        dq.append("0000")
        turns = 0

        while dq:
            num = len(dq)
            for i in range(num):
                string = dq.popleft()
                if string == target:
                    return turns
                if string in deadend:
                    continue
                deadend.add(string)
                dq.append(str((int(string[0]) + 1) % 10) + string[1:])
                dq.append(str((int(string[0]) - 1) % 10) + string[1:])
                dq.append(string[0] + str((int(string[1]) + 1) % 10) + string[2:])
                dq.append(string[0] + str((int(string[1]) - 1) % 10) + string[2:])
                dq.append(string[:2] + str((int(string[2]) + 1) % 10) + string[3:])
                dq.append(string[:2] + str((int(string[2]) - 1) % 10) + string[3:])
                dq.append(string[:3] + str((int(string[3]) + 1) % 10))
                dq.append(string[:3] + str((int(string[3]) - 1) % 10))
            turns += 1
        return -1