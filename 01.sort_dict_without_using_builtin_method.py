"""
youtube reference - @python_buzz
DSA - sorting(bubble) algorithm
tips - 
    variable swap
    for loops
    range function
    len fucntion
    comparision operator
"""

in_put = {
    "1":"one",
    "0":"zero",
    "3":"three",
    "-1":"-one"
}

output = {
    '-1': '-one', 
    '0': 'zero', 
    '1': 'one', 
    '3': 'three'
}

new_dict = {}
li = list(in_put)
len_of_li = len(li)
print(in_put)
print(type(in_put)) #dict

# convert dictionary to list
print(li)
print(type(li))

for i in range(len_of_li):
    for j in range(len_of_li - i -1):
        if int(li[j]) > int(li[j+1]):
            li[j] , li[j+1] = li[j+1],li[j] 
        
for key in li:
    new_dict[key] = in_put[key]
    
print(new_dict)


