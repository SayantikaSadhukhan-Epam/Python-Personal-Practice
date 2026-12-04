a=[1, 2, 3, 4, 5]
a.extend([6])
a.insert(0,2 )
b= list(a)



print(b)


list1 =[[1,2,3,4],[5,6,7,8]]
print([(x,y) for x in list1[0] for y in list1[1]])


list2 = [[x * 2 for x in row] for row in list1]
print(list2)


list3=[]
for row in list1:
    temp=[]
    for elements in row:
        temp.append(elements*2)
list3.append(temp)
