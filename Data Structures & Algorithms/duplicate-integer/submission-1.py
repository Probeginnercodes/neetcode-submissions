class Solution:
    def hasDuplicate(self, num: List[int]) -> bool: 

        seen = set () 

        for num in num: 
            if num in seen:
                return True
            seen.add(num)
        return False