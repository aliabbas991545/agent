mydict = {1:"Ali",2:'abbas',3:'zafar'}
print("\nDictionary with the use of Integer Keys:")
print(mydict)

myDict1 = {"name":'Ali',1:[1,2,3,4]}
print("\nDictionary with the use of mixed keys:")
print(myDict1)

Dict1 = dict({1:'Cat',2:'are',3:'life'})
print("\nDictionary with the use of dict():")
print(Dict1)

dict2 = dict([(1,'Ali'),(2,'Daniyal')])
print("\nDictionary with each item as a pair:")
print(dict2)

mydict3 = {1: 'Geeks', 2:'For',
           3:{'A':'Welcome','B':'To','C':'Geeks'}}

print(mydict3)

mDict = {}
print("Empty Dictionary:")
print(mDict)
mDict[0] = 'Python'
mDict[2] = 'Language'
mDict[3] = 1
mDict[3] = 'newvalue'
print("\nDictionary after adding 3 element:")
print(mDict)

mDict[2] = 'welcome'
print("\nUpdate key value:")
print(mDict)
mDict[5]={'Nested':{1:'life',2:'system'}}
print("\nAdding a Nested key:")
print(mDict)