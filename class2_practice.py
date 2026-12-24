from utility import min_num, max_number, find_occurrances

if __name__ =='__main__':
    numbers=[5,6,2,3,4,4,8]
    min_output= min_num(numbers)
    print ("min_numbers",min_output)
    min_num([-1,-2,-3,-4,-5])
    max_output= max_number(numbers)
    print("max_numbers",max_output)

    target = 5
    find_output= find_occurrances(numbers,target)
    print("occurances",find_output)
    nums=[10,20,20,30,30,30,40,30,40]
    """10:1 
    20:2
    30:4
    40:1"""


    d={}
    nums = [10, 20, 20, 30, 30, 30, 40, 30]
    for n in nums:
        if n in d: #20 in {10:1,20:2,30:4,40:1}
            d[n]=d[n]+1 #d[20]=d[20]+1
        else:
            d[n]=1
#{10:1,20:1,30:1} key=10 value=1
    print(d)