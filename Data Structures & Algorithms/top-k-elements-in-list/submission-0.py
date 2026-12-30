class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        my_set = set()
        for i in nums:
            my_set.add(i)

        my_dict = {}
        for i in my_set:
            my_dict[i] = 0

        for i in nums:
            my_dict[i] += 1

        ranked_list = []
        keys = my_dict.keys()
        keys_list = list(keys)
        values = my_dict.values()
        values_list = list(values)

        a = 0
        while a < k:
            max_val = max(values_list)

            b = 0
            for i in values_list:
                if i == max_val:
                    max_idx = b
                
                b+=1

            ranked_list.append(keys_list[max_idx])
            values_list.pop(max_idx)
            keys_list.pop(max_idx)
            
            a += 1

        return ranked_list

