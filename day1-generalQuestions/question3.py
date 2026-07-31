# Reverse a List: Write a function to reverse a given list

def rev(str):
  n = len(str)
  list = []
  for i in range(n-1 , -1 , -1):
    list.append(str[i])
  return ",".join(list).replace("," , "")

str = "hellow"
print(rev(str))
