# Find the smallest number in a list

nums = [5, 2, 9, 1, 7]

smallest = nums[0]  # Assume the first number is the smallest

for num in nums:
    if num < smallest:
        smallest = num

print('The smallest number is: ',smallest)


# Count how many even numbers are in a list

even_odd_nums = [5,8,2,6,9,4,3]
count = 0
for num in even_odd_nums:
    if num % 2 == 0:
        count += 1

print(f'the total no.of even numbers is {count}')


# Check whether a list is sorted in ascending order

# corrected code
ordered_list = [1,2,3,4,5,6,7,8,9]

for i in range(len(ordered_list)-1):
    if ordered_list[i] > ordered_list[i+1]:
        print('The list is not sorted in ascending order')
        break
    else:
        print('The list is sorted in ascending order')
        break    

# code with a bug
# left , right = 0, len(ordered_list) - 1
# is
# while left < right:
#     if ordered_list[left] > ordered_list[left + 1]:
#         is_sorted = False
#         break
#     left += 1
# 
# print(f'The list is sorted: {is_sorted}')






# Find the second largest number in a list

# corrected code
largest = float('-inf')         # smaller than any number
second_largest = float('-inf')

for num in nums:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print('The second largest number is:', second_largest)  # 7



# failed code
# largest = nums[0]
# second_largest = nums[1]

# for num in nums:
#  if second_largest > largest:
#      largest, second_largest = second_largest, largest

# print('The second largest number is: ', second_largest)






# Move all zeros to the end: [0, 1, 0, 3, 12] becomes [1, 3, 12, 0, 0]

# correct code
nums = [0, 1, 0, 3, 12]

write = 0
for read in range(len(nums)):
    if nums[read] != 0:
        nums[write], nums[read] = nums[read], nums[write]
        write += 1

print(nums)  # [1, 3, 12, 0, 0]

# failed code
# left , right = 0, len(zeros_to_end) - 1

# while left <= right:
#     if zeros_to_end[left] > zeros_to_end[right]:
#         zeros_to_end[left],zeros_to_end[right] = zeros_to_end[right], zeros_to_end[left]
#     left += 1
#     right -= 1

# print(zeros_to_end)





# Find the largest and smallest in one loop

