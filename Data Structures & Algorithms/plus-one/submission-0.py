class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = ""

        for num in digits:
            res += str(num)

        total = int(res) + 1
        ans = []

        for num in str(total):
            ans.append(int(num))

        return ans