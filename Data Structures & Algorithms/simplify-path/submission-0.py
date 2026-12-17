class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        cur = []

        for c in path + "/":
            if c == "/":
                name = "".join(cur)
                if name == "..":
                    if stack:
                        stack.pop()
                elif name != "" and name != ".":
                    stack.append(name)
                cur.clear()
            else:
                cur.append(c)

        return "/" + "/".join(stack)