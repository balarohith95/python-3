#patterns=*
#1

for x in range(5):
    str=""
    for y in range(x+1):
        str+="*"
    print(str)

for x in range(5,0,-1):
    str=""
    for y in range(x):
        str+="*"
    print(str)

#2


for x in range(1,6):
    str=0
    for y in range(x):
        str=str*10+x
    print(str)


for x in range(5,0,-1):
    str=0
    for y in range(x):
        str=str*10+x
    print(str, end="")
    print()

#3

for x in range(1,6):
    str=0
    for y in range(x+1):
        str=str*10+y
    print(str)


for x in range(5,0,-1):
    str=0
    for y in range(x+1):
        str=str*10+y
    print(str)

#4

for x in range(1,6):
    square=x*x
    sum=0
    for y in range(x) :
        if x>3:
         sum=sum*100+ square
        else:
            sum=sum*10+ square
    print(sum)

for x in range(5,0,-1):
    square=x*x
    sum=0
    for y in range(x) :
        if x>3:
         sum=sum*100+ square
        else:
            sum=sum*10+ square
    print(sum,end="")
    print()

#5

for x in range(97,102):
    str=""
    for y in range(97,x+1):
        str+=chr(x)
    print(str)


for x in range(5,0,-1):
    str=chr(96+x)
    for y in range(x):
     print(str, end="")
    print()

#6

for x in range(97,102):
    str=""
    for y in range(97,x+1):
        str+=chr(y)
    print(str)




for x in range(5,0,-1):
    str=""
    for y in range(97,97+x):
        str+=chr(y)
    print(str)









