# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        n = len(pairs)
        ans = []
        for i in range(n):
            cur = pairs[i]
            j = i - 1
            while j >= 0 and cur.key < pairs[j].key:
                pairs[j + 1] = pairs[j]
                j -= 1
            pairs[j + 1] = cur
            ans.append(pairs[:])
        return ans

    

                
        