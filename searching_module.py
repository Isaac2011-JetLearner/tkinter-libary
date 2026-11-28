# nums = [1,2,3,4,5,6,7,8,9,1]
# # linear search
# found = False
# keep = int(input("Enter a number"))
# for num in nums:
#     if keep == num:
#         print("you have found "+ str(num))
#         found = True
#         break

# if found == False:
#     print("Your number is not in the list.")

# binary search, the list must be in an accending/desenc ing order
num_2 = [2,5,7,9,11,13,15,17,19]
found = False
ask = int(input("Enter a Number "))
start = 0 
end = len(num_2)-1
while start<=end:
    middle = (start+end)//2
    if ask == num_2[middle]:
        print("You found the number"+ str(num_2[middle]))
        found = True
        break

    elif num_2[middle] < ask:
        end = middle-1

    elif num_2[middle]> ask:
        start = middle+1

if found == False:
    print("Your number is not in the list.")

