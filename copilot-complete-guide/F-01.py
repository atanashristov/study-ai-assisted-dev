def calculate_difference_in_days(date1, date2, difference_type):
    """
    Calculate the difference in days between two dates based on the specified type.

    Parameters:
    date1 (str): The first date in 'YYYY-MM-DD' format.
    date2 (str): The second date in 'YYYY-MM-DD' format.
    difference_type (str): The type of difference to calculate ('seconds', 'minutes', 'hours', 'days', 'weeks', 'months', 'years').

    Returns:
    int: The difference in the specified unit.
    """
    from datetime import datetime, timedelta

    # Parse the input dates from string to datetime objects using the specified format ('YYYY-MM-DD')
    d1 = datetime.strptime(date1, '%Y-%m-%d')
    d2 = datetime.strptime(date2, '%Y-%m-%d')

    # Calculate the difference in days
    delta = d2 - d1

    # Return the difference based on the specified type
    if difference_type == 'seconds':
        return int(delta.total_seconds())
    elif difference_type == 'minutes':
        return int(delta.total_seconds() / 60)
    elif difference_type == 'hours':
        return int(delta.total_seconds() / 3600)
    elif difference_type == 'days':
        return delta.days
    elif difference_type == 'weeks':
        return delta.days // 7
    elif difference_type == 'months':
        return (d2.year - d1.year) * 12 + (d2.month - d1.month)
    elif difference_type == 'years':
        return d2.year - d1.year
    else:
        raise ValueError("Invalid difference type specified.")
