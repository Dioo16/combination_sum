class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        combinations = []
        for candidate in candidates:
            multiplier = target // candidate
            while multiplier != 0:
             possible_combinations = []

             right_combination = target - candidate * multiplier
             divisors = [n for n in candidates if n != 0 and right_combination % n == 0]

             if target == candidate:
                 combinations.append([candidate])
             else:
                for divisor in divisors:
                    divisor_multiplier = int(right_combination / divisor)
                    possible_combinations = [candidate] * multiplier
                    possible_combinations.extend([divisor] * divisor_multiplier)

                if 
       

             multiplier -= 1

        return combinations
                

               
            


# [2,3,6,7]  target = 7
# 5 -> 2,2,3
# 5 -> 2,2,1,1,1
# [[2,2,3],[7]]

# [2,3,5]  target = 8
# [[2,2,2,2],[2,3,3],[3,5]]

# candidates = [2], target = 1
# []

test = Solution()
test.combinationSum([7,3,2], 18)