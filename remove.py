def remove(nums, val):
    n = len(nums)
    i = 0
    k = 0
    p = 0
    while i <= n-1:
        if nums[i]!=val:
            nums[p] = nums[i]
            p += 1
        i += 1
    return p


if __name__ == "__main__":
    nums=[0,1,2,2,3,0,4,2]
    val = 2
    k = remove(nums,val)   
    print(k,nums) 

