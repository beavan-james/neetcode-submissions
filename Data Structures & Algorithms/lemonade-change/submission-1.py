class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        counter = {5: 0, 10: 0, 20: 0}
        for i in bills:
            print(counter, i)
            if i == 5:
                counter[5] += 1
            else:
                extra = i - 5
                if extra == 15:
                    if (counter[5] < 1 or counter[10] < 1) and counter[5] < 3:
                        return False
                    else:
                        if counter[10] > 0:
                            counter[10] -= 1
                            counter[5] -= 1
                        else:
                            counter[5] -= 3
                if extra == 5:
                    if counter[5] < 1:
                        return False
                    else:
                        counter[5] -= 1
                        counter[10] += 1
        return True