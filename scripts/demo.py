'''
pattern
'''
print("Enter the number of rows: ")
rows = int(input())
for i in range (rows):
    if i%2==0:
        for j in range(i//2):
            print(" ")
    else:
        for j in range(1):
            print("*")