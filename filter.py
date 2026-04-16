#filter
'''a=[3,7,8,9,0,1,2,5,10,20,40,45]
if a%2==0:
    print(a)'''#error

'''for i in a:
    if i%2==0:
        print(i)'''

'''b=list(filter(lambda a:a%2==0,a))
print(b)'''

'''b=list(filter(lambda a:a%2!=0))
print(b)'''

#[],(),{}
'''a=[]
print(type(a))

b=()
print(type(b))

c={}
print(type(c))

d=set()
print(type(d))'''

'''a=[ [],(),set(),{}," ",None,5,9.0,"python",7+6j,True,False]
b=list(filter(None,a))
print(b)'''

#map()-> each object from a collection and forms a new collection
'''a=[3,6,9,10,20,30,50,60]
b=[4,8,12,15,20,25,40,60]

c=list(map(max,a,b))
print(c)

d=list(map(min,a,b))
print(d)'''

'''a=input("data1")
b=input("data2")
print(a+b)

a,b=[x for x in input("Enter the names").split("'")]
print(a+b)

a,b=input("Enter the names").split(",")
print(a+b)

a=int(input("a value"))
b=int(input("b value"))
print(a+b)

a,b=[int(x) for x in input("Enter the values").split(",")]
print(a+b)

a,b=int(input("Enter the values").split(","))
print(a+b) #error

a,b=map(int,input("Enter the values").split(","))
print(a+b)

a,b=map(str,input("Enter the values").split(","))
print(a+b)

a=tuple(map(int,input("Enter the values").split(","))
print(a)

a=set(map(int,input("Enter the values").split(","))
      print(a)
      
a=list(map(str,input("Enter the values").split(","))
       print(a)

a= list(map(eval,input("enter the values").split(","))
        print(a)'''


#dictionary
'''a=input("enter the key and value")
b=dict(i.split(":")for i in a.split(","))
print(b)'''





        
        
          
          
          






















      


      
       
