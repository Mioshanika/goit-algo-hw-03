from datetime import datetime

# Returns the number of days between passed date and today.
# Passed date must be a string in format 'YYYY-MM-DD'.
# If the date is in the past - returns a negative number.
# If the date string is invalid - returns None.
def get_days_from_today(date:str) -> int | None:
    dt_date = None
    today = datetime.now().date()
    try:
        dt_date = datetime.strptime(date, '%Y-%m-%d').date()
    except ValueError:    
        print('Invalid date format. Please use "YYYY-MM-DD".')
    except TypeError:    
        print('Invalid date format. Please use "YYYY-MM-DD".')
    if dt_date:
        days_from_today = (dt_date - today).days
        return days_from_today
    return None