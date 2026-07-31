# Find the second highest number in a list

def secondHigh(list):
  first = 0
  sec = 0
  for num in list:
    if sec < num:
      if num < first:
        sec = num
      else:
        first = num
  return sec

list = [100,200,312,1223,411,90,123,234,241,53,87]
print("second largest element :", secondHigh(list))