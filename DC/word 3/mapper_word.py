import sys

for line in sys.stdin:

    words = line.strip().split()

    for word in words:
        print(f"{word}\t1")
        
        
        
# type input.txt | python mapper_char.py | sort | python reducer_char.py