#Creating a salary management system


#List of Holidays and payed leaves
holidays = [7,9,20,30,22]
leave = [8,9,10,11]

#total days in a month
total_dmonth = 31

#salary of one day
sa_d = 2000

#calculation of salary
absent_days = len(leave)
working_days = total_dmonth - absent_days

salary = working_days*sa_d 

#printing total salary
print(f"Total salary of the month is {salary}")
