marks = [78, 45, 92, 33, 67, 88]
pass_marks = 78
fail_marks = 33
pass_count = 0

for i in marks:
    if i >= pass_marks:
        print(f"{i} - Pass")
        pass_count += 1
    else:
        print(f"{i} - Fail")

print("Total Pass:", pass_count)
