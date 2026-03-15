def majority(nums):
    nums.sort()
    n = len(nums)
    i = 1
    c = 1
    k = 0
    while i< n:
        if nums[i] == nums[i-1]:
            c += 1
            i += 1
        else: 
            i += 1
            c = 1

        if k < c :
            k = c
    return k
if __name__ == "__main__":
    nums = [1,1,2,2,2,2,1,1,2, 4,5,4,5,4,4,4,4,4,4]
    k = majority(nums)
    print(k, nums)