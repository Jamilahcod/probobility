set1={"A","B","C","D","F"}
set2={"A","B","C","D","F","L","Z"}

union =set1.intersection(set2)
total_guests=list(union)

print("Total guests to be invited ",len(total_guests))
print("Guest list= ",total_guests)
