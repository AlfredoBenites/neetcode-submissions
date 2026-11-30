class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        def valid_window(end, count, start, k):
            return end + 1 - start - count <= k

        longest = 0
        letters = set(s)

        for letter in letters:
            start = 0
            count = 0

            for end in range(len(s)):
                if s[end] == letter:
                    count += 1
                
                while not valid_window(end, count, start, k):
                    if s[start] == letter:
                        count -= 1
                    start += 1
                
                longest = max(longest, end + 1 - start)
        
        return longest
