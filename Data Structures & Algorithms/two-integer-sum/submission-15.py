class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        my_dict = {}
        my_set = set()
        target_list = []

        for val in nums: 
            my_set.add(val)

        for i in my_set:
            my_dict[i] = nums.count(i)

        key_list = my_dict.keys()

        for i in key_list:
            if i+i == target and my_dict[i] > 1:
                target_list = [j for j, x in enumerate(nums) if x == i]

                return target_list
                
            for j in key_list: 
                if i+j == target:
                    min_idx = min(nums.index(i), nums.index(j))
                    max_idx = max(nums.index(i), nums.index(j))

                    target_list.append(min_idx)
                    target_list.append(max_idx)
                
                    return target_list


        


            
