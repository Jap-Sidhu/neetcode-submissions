class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        n = len(nums)

        # Count frequencies
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        # Create buckets
        bucket = []

        for i in range(n + 1):
            bucket.append([])

        # Put numbers into buckets
        for num in count:
            frequency = count[num]
            bucket[frequency].append(num)

        # Get top K frequent numbers
        result = []

        for i in range(n, 0, -1):
            for num in bucket[i]:
                result.append(num)

                if len(result) == k:
                    return result