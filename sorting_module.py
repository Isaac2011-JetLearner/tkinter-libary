nums = [1,3,4,2,6,8,5,11,46]
#selection sorting

for i in range(len(nums)):
    keep = nums[i]
    index = i
    for j in range(i+1,len(nums)):
        if nums[j]<keep:
            keep = nums[j]
            index = j
    temp = nums[i]
    nums[i] = keep
    nums[index] = temp

print(nums)

    