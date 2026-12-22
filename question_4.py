def question_4(input_list):
    new_l = [] # new list to store th safe and boom
    for arr in input_list:
        t_list = []
        for i in arr:
            if i % 2 == 0: # check if the number in arr is divisible by 2
                t_list.append('boom') # add boom to t_list
            else:
                t_list.append('safe') # everything else is add safe to t_list
        new_l.append(t_list) # add the new_l with the t_list
    safe_cell_sum =0
    boom_near_safe =0
    m = len(input_list) # m = row, the number of row in the input list
    n = len(input_list[0]) # n = column, the number of column in the input list
    for i in range(m): # check every row index
        for j in range(n): # check every column index
            if input_list[i][j] % 2 != 0: # check if the number is odd (safe)
              safe_cell_sum += input_list[i][j] # add the number to safe cell sum
              for k in range(i - 1, i + 2): #check the row above and the row below
                for l in range(j - 1, j + 2): #check the column in the left and the column in the right
                  if 0 <= k < m and 0 <= l < n: # make sure that m,k,n is in the range of the list
                    if input_list[k][l] % 2 == 0: #check if the cell near is even (boom)
                        boom_near_safe+=input_list[k][l]
                avg = boom_near_safe / safe_cell_sum
    if safe_cell_sum > 0: # check if there are any odd nuber (safe)
        avg = boom_near_safe / safe_cell_sum
        rounded_avg = round(avg, 2)
        print(rounded_avg)
    else:
        print(0) #if no safe, print 0
        question_4(input_list)
