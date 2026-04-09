from datetime import date, datetime     # чтоб узнать время и дату
import os                # чтобы узнать имя пользователя
import pandas as pd

def log(func):
    def wrapper(*args, **kwargs):         # как показал Александр Геннадьевич
        original_result = func(*args, **kwargs)

        username = os.getlogin()
        func_name = func.__name__
        todays_date = date.today().strftime('%d-%m-%Y')
        time_now = datetime.now().strftime('%H:%M:%S')

        if os.path.exists("logs.csv"):        # проверяем существование файла с логами
            file_df = pd.read_csv('logs.csv')
            new_id = len(file_df)
            new_row = pd.DataFrame({'id': [new_id], 'pc_username': [username], 'function_name': [func_name], 'Date in "date.month.year"': [todays_date], 'Time': [time_now]})
            new_row.to_csv('logs.csv', mode='a', header=False, index=False)     # режим а это append, header уже есть, index также есть, не нужно добавлять еще

        else:
            df = pd.DataFrame({
                'id': [0], 'pc_username': [username], 'function_name': [func_name], 'Date in "date.month.year"': [todays_date], 'Time': [time_now]})
            df.to_csv('logs.csv', index=False)

        return original_result
    return wrapper