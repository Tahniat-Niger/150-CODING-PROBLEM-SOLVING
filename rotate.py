def rotate(nums, k):
    n = len(nums)
    k = k%n
    nums[:] = nums[-k:]+nums[:-k]

if __name__ == "__main__":
    nums = [1,2,3]    
    k = 3

    rotate(nums, k)
    print(nums)