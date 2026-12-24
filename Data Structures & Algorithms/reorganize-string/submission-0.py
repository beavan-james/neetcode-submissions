class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        # Use negative counts for a max-heap
        max_heap = [(-cnt, char) for char, cnt in counts.items()]
        heapq.heapify(max_heap)
        
        res = []
        prev_cnt, prev_char = 0, ""
        
        while max_heap:
            cnt, char = heapq.heappop(max_heap)
            res.append(char)
            
            # Push the previous character back now that we've placed a different one
            if prev_cnt < 0:
                heapq.heappush(max_heap, (prev_cnt, prev_char))
            
            # Decrement remaining count (since cnt is negative, adding 1 moves toward 0)
            prev_cnt = cnt + 1
            prev_char = char
            
        # If we couldn't use all characters, a valid arrangement doesn't exist
        return "".join(res) if len(res) == len(s) else ""
