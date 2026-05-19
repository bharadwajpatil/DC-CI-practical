import sys

for line in sys.stdin:
    line = line.strip()

    for ch in line:
        if ch != " ":
            print(f"{ch}\t1")
            
            
# type input.txt | python mapper_char.py | sort | python reducer_char.py