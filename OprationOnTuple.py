#empty tuple
my_t1 = () #can be writen nlike my_tuple instead my_t1
print(my_t1)

# tuple haveing intigers
my_t1 = (1, 2, 3)
print(my_t1) #prints tuple

#mixed. data types
my_t1 = (1, 'hello', 3.4)
print(my_t1)

#nested tuple
my_t1 = ('mouse', [8,4,6],(1,2,3,4))
print(my_t1)

#accending tuple
my_t1 = ('p','e','m','1','2',3)
print(my_t1)
print(my_t1[0])
print(my_t1[2])
#nest index
n_tuple = ('mouse', [8,4,6],(1,2,3,4))
print(n_tuple[0][3])
print(n_tuple[1][1])
#sliceing
print('sliced :',my_t1[1:4])

#itration through tuple
for letter in (my_t1):
    print('hello', letter)