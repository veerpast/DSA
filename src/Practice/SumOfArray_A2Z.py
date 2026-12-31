class Solution:
    def array_sum(self, nums: list[int]) -> int:
        total = 0
        
        for value in nums:
            total += value
        return total
    
if __name__ == "__main__":
    
    nums = [1, 2, 3, 4, 5]
    solution = Solution()
    
    print(solution.array_sum(nums))
            
            
        