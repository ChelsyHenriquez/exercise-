

import matplotlib.pyplot as plt 

def average(ls):
    average=sum(hours)/len(hours)
    print (average)
def prop_above(ls):
    count=0
    if hour in hours>average(hours):
        count=count+1
    print(count/len(hours))
    




fhandle=open('StudentExercise.csv')
hours=[]

for line in fhandle:
    nums=line.split(',')
    firstnum=nums[0]

    if firstnum!='':
        
           if firstnum!="Exercise":
               hours.append(float(firstnum))
               
plt.hist(hours, bins=7)
plt.ylabel('counts')
plt.title('hours of exercise')
average(hours)
prop_above(hours)
plt.show()

