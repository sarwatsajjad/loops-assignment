nums = [3, 5, 3, 8, 5, 3, 9]
result = {}
count=0
for num in nums:
    if num in result:
        result[num] += 1
    else:
        result[num] = 1
print("Count:", result)
print("Unique:", list(result.keys()))
most_frequent = max(result, key=result.get)
print("Most frequent:", most_frequent)
