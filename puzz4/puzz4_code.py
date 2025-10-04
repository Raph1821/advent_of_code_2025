test = "test4_data.txt"
puzz = "puzz4_data.txt"

grid = []
with open(puzz) as file :
    for line in file :
        line = line.strip()
        if line :
            grid.append(line)

# Part 1
def check_word(grid,word,dx,dy) :
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    for y in range(rows) :
        for x in range(cols) :
            match = True 
            for k in range(len(word)) : 
                nx = x + k*dx
                ny = y + k*dy
                if not (0 <= nx < cols and 0 <= ny < rows) or grid[ny][nx] != word[k] :
                    match = False
                    break
            if match :
                count += 1
    return count


word = "XMAS"
total = 0
directions = [(1,0), (-1,0), (0,1), (0,-1), (1,1), (-1,1), (1,-1), (-1,-1)]

for dx,dy in directions :
    total += check_word(grid,word,dx,dy)

print(f"Total number of the word {word} in the grid is {total}")

# Part 2
rows = len(grid)
cols = len(grid[0])

def is_mas(word) :
    return word == "MAS" or word == "SAM" 

count = 0
for y in range(1,rows - 1) :
    for x in range(1,cols - 1) :
        diag1 = grid[y-1][x-1] + grid[y][x] + grid[y+1][x+1]
        diag2 = grid[y-1][x+1] + grid[y][x] + grid[y+1][x-1]
        if is_mas(diag1) and is_mas(diag2) :
            count += 1

print(f"Total X-MAS puzzles found: {count}")