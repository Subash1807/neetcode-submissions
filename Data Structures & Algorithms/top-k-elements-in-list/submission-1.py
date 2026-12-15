class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        nums_counter = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        result = []
        for i in range(k): 
            result.append(nums_counter[i][0])
        return result

        
        