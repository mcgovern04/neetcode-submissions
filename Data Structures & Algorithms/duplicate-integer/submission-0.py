class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        array_set = set()

        for i in nums:
            before = len(array_set)
            array_set.add(i)
            after = len(array_set)

            if before == after:
                return True

        return False


        