list1 = [42, "hello", 3.14, True, None, [1, 2, 3], {"a": 1, "b": 2}]
print(list1[0:3])
print(list1[3:])
print(list1[:5])
print(list1[2:6])
print(list1[-3:])
 
  
 

 # 2
list2 = ["apple", 10, False, [4, 5, 6], {"x": "y"}, 7.89, None]
print(list2[1:4])
print(list2[:2])
print(list2[3:])
print(list2[-4:-1])
print(list2[-2:])

  
 # 3
list3 = [100, "banana", {"fruit": "mango"}, [9, 8, 7], True, 5.5, None, "end"]
print(list3[:4])
print(list3[4:])
print(list3[2:6])
print(list3[-5:])
print(list3[-7:-3])

 # 4
list4 = [["nested", "list"], 25, None, {"key": "value"}, False, "string", 0.001]
print(list4[1:5])
print(list4[:3])
print(list4[3:])
print(list4[-4:])
print(list4[-6:-2])

# 5
list5 = [True, {"a": [1, 2]}, 50, "middle", 99.99, [10, 20, 30], None, "last"]
print(list5[:5])
print(list5[5:])
print(list5[2:7])
print(list5[-3:])
print(list5[-6:-1])

fruits = ["apple", "banana", "mango", "orange"]

#Add "grape" to the end of the list.,

fruits.append("grape")
print(fruits)
#Insert "cherry" at index 2.,
fruits[2] = "cherry"
print(fruits)
#Remove "banana" from the list.,
fruits.remove("banana")
print(fruits)
#Replace "orange" with "watermelon".
fruits[3] = "watermelon"
print(fruits)
#Extend the list with ["pear", "kiwi"].
fruits.insert(0,"pear")
fruits.insert(1,"kiwi")
print(fruits)

data = [10,20,30,40,50]
#append 60 to the list.
data.append(60)
print(data)
#insert 15 at index 1.
data.insert(1, 15)
print(data)
#Remove the first element from the list
data.remove(10)
print(data)
#change the value at index 3 to 45
data[3] = (45)
print(data)
#add [70,80] as a seperate element to the list
data.append([70,80])
print(data)

colors = ("red", "blue","green","yellow")
#convert the tuple to list
colors = list(colors)
print(type(colors))
colors.insert(4, "purple")
print(colors)
#replace "blue" with "black"
colors[2] = "black"
print(colors)
#convert back to tuple
colors = tuple(colors)
print(type(colors))

number = (1,2,3,4,5)
#concantinate it with another tuple (6,7,8)
number1 = (1,2,3,4,5)
number2 = (6,7,8)
print(number1 + number2)
#slice the first four elements from the tuple
print(number[0:4])
number = list(number)
print(type(number))
#convert to tuple to a list and remove
number.remove(3)
print(number)
#convert back to tuple
number = tuple(number)
print(type(number))
