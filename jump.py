def canJump(nums):
        n = len(nums)
        i = 0
        jump = 0
        far = 0
        current = 0
        if n == 1: return 0
        if nums[0] >= n-1 : return 1
        while i < n-1:
              far = max(far, i+ nums[i])
              if i == current:
                    jump +=1
                    current = far
              i += 1
        return jump
          
if __name__ == "__main__":
    nums = [1,2,3,4]
    k = canJump(nums)
    print(k)
    
   

