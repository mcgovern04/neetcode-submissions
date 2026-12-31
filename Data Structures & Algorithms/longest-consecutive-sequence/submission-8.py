class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
    
        my_set = set(nums)
        long = 0

        if not nums: 
            return 0


        for i in my_set:
            if i-1 not in my_set:
                cur = i
                count = 1
            
                while cur+1 in my_set:
                    cur += 1
                    count +=1

                long = max(long, count)


        return long
        
    
    '''
        my_set = set()
        my_list = []

        for i in nums:
            my_set.add(i)
        
        max_count = 0
        count = 1
        j=-9999
        count_list = []

        if not nums:
            return 0

        for i in sorted(my_set):

            if j+1 == i:
                count += 1

                if i == max(my_set):
                    count_list.append(count)
            
            else:
                count_list.append(count)
                count = 1

            j = i

        return max(count_list)
    '''


            


