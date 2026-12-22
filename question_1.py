def question_1(x, a):
  y = ((a**2) * x +(2 * x) -7)/ (x**(a%3)+3)
  rounded_y = round(y, 2) # round the result of the function to two digits after the point
  print(rounded_y)
  question_1(x,a)
