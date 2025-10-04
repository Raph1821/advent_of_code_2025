import re

test = "test3_data.txt"
test_enabled = "test3_prime_data.txt"
puzz = "puzz3_data.txt"

# Part 1
with open(puzz,"r",encoding="utf-8") as file :
    memory = file.read()

# Regex Version
pattern = r"mul\((\d{1,3}),(\d{1,3})\)"
total_R = 0
for x,y in re.findall(pattern, memory) :
    total_R += int(x) * int(y)
print(f"Regex Version -> Final result : {total_R}")

# Non-Regex Version
i = 0
total_NR = 0
while i < len(memory) :
    if memory[i:i+4] == "mul(" :
        j = i + 4
        while j < len(memory) and memory[j] != ")" :
            j += 1
        if j < len(memory) :
            try :
                x,y = memory[i+4:j].split(",")
                total_NR += int(x) * int(y)
            except:
                pass
    i += 1
print(f"Non-Regex Version -> Final result : {total_NR}")

# Part 2
i = 0
total_NR_enabled = 0
enabled = True
while i < len(memory) :
    # detect do & don't
    if memory[i:i+4] == "do()" :
        enabled = True
        
    elif memory[i:i+7] == "don't()" :
        enabled = False

    # detect mul
    if memory[i:i+4] == "mul(" :
        j = i + 4
        while j < len(memory) and memory[j] != ")" :
            j += 1
        if j < len(memory) and enabled :
            try :
                x,y = memory[i+4:j].split(",")
                total_NR_enabled += int(x) * int(y)
            except:
                pass
    i += 1
print(f"Non-Regex Version do() & don't() -> Final result : {total_NR_enabled}")
