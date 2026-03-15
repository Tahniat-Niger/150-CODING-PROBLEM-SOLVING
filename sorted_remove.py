def remove_sorted(nums):
    n = len(nums)
    i = 1
    k = 1
    p = 0
    while i < n:
        if nums[i] == nums[k-1] and p==0:
            nums[k] =  nums[i]  
            k += 1
            p = 1
        elif nums[i] != nums[k-1]:
            p=0
            nums[k] = nums[i]
            k += 1
        i += 1
    return k
        

if __name__ == "__main__":

    nums = [1,1, 2,2,2,4,5,5,7]
    k = remove_sorted(nums)

    print(k, nums)