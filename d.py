wallLevel=[]
numWall=int(input("Enter the number of walls to be built"))
volLevel=[]

for i in range(0,numWall):
    level=int(input("Enter the level of walls"))
    wallLevel.append(level)
for i in range(0,numWall):
    for j in range(0,numWall):
     volume=(min(wallLevel[i],wallLevel[j]))*abs(j-i)
     volLevel.append(volume)

print("the maximum water volume is =",max(volLevel))