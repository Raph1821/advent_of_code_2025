left=[]
right=[]

test = "test1_data.txt"
puzz = "puzz1_data.txt"

# Part 1
with open(puzz, "r") as file:
    for line in file:
        x_str , y_str = line.strip().split()
        x=int(x_str)
        y=int(y_str)
        # print(f"x = {x}, y = {y}")
        left.append(x)
        right.append(y)


def n_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0,n-i-1):
            if lst[j] > lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]
    return lst

# Or using directly the method "sort()", both are equivalent
# left.sort()
# right.sort()

left=n_sort(left)
right=n_sort(right)

total_distance=0
for i in range(len(left)):
    x=left[i]
    y=right[i]
    # print(f"Pair: ({x}, {y}) -> Distance: {abs(x-y)}")
    total_distance+=abs(x-y)

print(f"Total Distance: {total_distance}")

# Part 2
similarity_score=0
for i in range(len(left)):
    simi = 0
    x = left[i]
    for j in range(len(right)):
        y = right[j]
        if x == y:
            simi += 1
    local_simi_score = simi * x
    similarity_score += local_simi_score

print(f"Similarity Score: {similarity_score}")


