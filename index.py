#Maximum sub array sum and the sub array which has the maximum sum is present in the same index of both the list created above
a = "1 2 3 -2 5"
nums = list(map(int, a.split()))

sub_arrays = []
sub_arrays_sum = []

#sub arrays and sum of it is present in the same index of both the list created above

for i in range(len(nums)):
    for j in range(i, len(nums)):
        sub_list = nums[i : j+1]
        sum_of_sub_list = sum(sub_list)
        sub_arrays.append(sub_list)
        sub_arrays_sum.append(sum_of_sub_list)
        
max_index = sub_arrays_sum.index(max(sub_arrays_sum))

x = list(map(str, sub_arrays[max_index]))

print(" ".join(x))