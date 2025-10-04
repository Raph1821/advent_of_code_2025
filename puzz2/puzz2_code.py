test = "test2_data.txt"
puzz = "puzz2_data.txt"

# Part 1
def is_safe(report) :
    all_increasing = True
    all_decreasing = True

    for i in range(len(report)-1) :
        diff = report[i+1] - report[i]
        if diff == 0 or abs(diff) > 3 :
            return False
        
        if diff < 0 :
            all_increasing = False
        elif diff > 0 :
            all_decreasing = False

    if all_increasing or all_decreasing :
        return True
    else :
        return False

# Part 2
def is_safe_with_damper(report) :
    if is_safe(report) :
        return True
    
    for i in range(len(report)) :
        new_report = report[:i] + report[i+1:]
        if is_safe(new_report) :
            return True
    return False


safe_count = 0
safe_count_damper = 0

with open(puzz, "r") as file :
    for line in file :
        report = []
        for x in line.strip().split() :
            report.append(int(x))
        if is_safe(report) :
            # print(f"Report {report} is Safe")
            safe_count += 1
        else : 
            # print(f"Report {report} is Unsafe")
            safe_count = safe_count
        if is_safe_with_damper(report) :
            # print(f"Report {report} is Safe with Damper")
            safe_count_damper += 1
        else :
            # print(f"Report {report} is Unsafe even with Damper")
            safe_count_damper = safe_count_damper

print("Before Damper:")
print(f"Total Safe Reports: {safe_count}")
print("After Damper:")
print(f"Total Safe Reports: {safe_count_damper}")
