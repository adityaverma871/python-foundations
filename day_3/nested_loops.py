for i in range(1,8):
    for j in range(2,9):
        print(i,j)



#printing stars
for i in range(1,6):
    for j in range(i):
        print("*", end ="")

    print()            

#- The outer loop controls the number of rows.
#  The inner loop controls the number of stars.
#  end="" prevents print() from moving to a new line after every star.
# The final print() moves to the next row.    