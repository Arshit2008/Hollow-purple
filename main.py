def week():
    def calculate(First_day , Day_num):
        week = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
        First = week.index(First_day.capitalize())           #finds the number for the first day of the year
        Day = ((Day_num - 1)+ First)%7                       #finds the day based to the first days value

        return f'''The first day of the year is {week[First]}
The day on the number {Day_num} is {week[Day]}'''    # returns the whole as a f-stringe


    first_day = input('Whats the first day of the year: ')#day name
    day_number = input('Whats the day you want to find : ')#number to find
    print()  #to add space between lines

    if day_number.isdigit():
        day_number = int(day_number)  #if the no. is a digit we convert it to integer
                                      #for further calculations
        if 2<=day_number<=365:
            print(calculate(first_day, day_number))
        else:
            print('The next time please enter the digit between 2 and 365.')

    else:
        print('Please enter a digit next time !!')


T = True
week()
while T:
    print()
    ask_again = input ('Do you want to re-run the program : ')
    if ask_again.capitalize() == 'Yes':
        week()
    elif ask_again.capitalize() == 'No':
        print('Thank you for using the programm')
        T = False
        break
    else:
        print('Please re-run the program with the correct information!')