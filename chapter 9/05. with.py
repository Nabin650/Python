f= open("file.txt")
print(f.read())
f.close

#the same can be be written using with statement like this:
with open("file.txt") as f:
    print(f.read())

#you dont have to explicityly close the file