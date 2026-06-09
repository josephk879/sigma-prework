from datetime import datetime

def calculate_age():
    '''Function that takes a date and calculates
      the age of someone born on that date'''
    
    date = input('Enter a date (DD-MM-YYYY): ')
    date_formatted = datetime.strptime(date, "%d-%m-%Y")

    current_date = datetime.now()
    age = current_date.year - date_formatted.year

    ## Has their birthday already happened this year
    if (current_date.month, current_date.day) < (date_formatted.month, date_formatted.day):
        age -= 1
    
    print(age)
    
calculate_age()