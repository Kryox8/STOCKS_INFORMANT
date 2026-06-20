import requests
import json
import os
import datetime
from datetime import date,timedelta,datetime,time
from zoneinfo import ZoneInfo
from twilio.rest import Client

#--------------------

account_sid = os.environ["SMS_API_SID"]
auth_token = os.environ["SMS_AUTH_TOKEN"]
client = Client(account_sid, auth_token)

#--------SMS INFO ABOVE------

today = date.today()
market_time = datetime.now(ZoneInfo('America/New_York')).time()
target_time = time(16,5)

week_name = today.strftime('%A')
foramted_today = today.strftime(r'%Y-%m-%d')


days_of_the_week = ['Monday','Tuesday','Wednesday','Thursday','Friday']



#-----------DATE TIME INFO ABOVE -------


api_key = os.environ['NEWS_API']

url = ('https://newsapi.org/v2/everything?'
       'q=TSLA&'
       f'from={foramted_today}&'
       'sortBy=popularity&'
       f'apiKey={api_key}')


relevant_news = {'stories' : []}
num_stories = len(relevant_news)
trusted_sources = ['GlobeNewswire','Financial Post','24/7 Wall St.','CNBC','MarketWatch']

response = requests.get(url)

json_data = response.json()


total_news = json_data['articles']



for story in total_news:
       if story['source']['name'] in trusted_sources:
              temporary_dict = {'title':story['title'],'url' : story['url']}
              relevant_news['stories'].append(temporary_dict)
              
              

       else:
          pass








       
#------------------NEWS API INFO ABOVE---------------------------
api_key = os.environ['ALPHA_ADVANTAGE_API_KEY'] 
stock_of_choice = 'TSLA'
url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={stock_of_choice}&apikey={api_key}'

response = requests.get(url=url)

json_data = response.json()

#CHECK FOR WEEKENDS
period_stocks = json_data['Time Series (Daily)']

def trading_days():
    
    current_day = date.today()
    current_day_formated = current_day.strftime(r'%Y-%m-%d')
    current_day_name = current_day.strftime('%A')

    first_valid = current_day - timedelta(days=1)
    first_valid_formated = first_valid.strftime(r'%Y-%m-%d')
    first_valid_name = first_valid.strftime(r'%Y-%m-%d')

    second_valid = current_day - timedelta(days=2)
    second_valid_formated = second_valid.strftime(f'%Y-%m-%d')
    second_valid_name = second_valid.strftime(r'%Y-%m-%d')

    if current_day_name == 'Wednesday' or current_day_name == 'Thursday' or current_day_name == 'Friday':
        return [first_valid_formated,second_valid_formated]

    elif current_day_name == 'Monday':
        first_valid_monday = current_day-timedelta(days=3)
        second_valid_monday = current_day-timedelta(days=4)
        return [first_valid_monday.strftime(r'%Y-%m-%d'),second_valid_monday.strftime(r'%Y-%m-%d')]

    elif current_day_name == 'Saturday':
        first_valid_saturday = current_day - timedelta(days=1)
        second_valid_saturday = current_day - timedelta(days=2)
        return [first_valid_saturday.strftime(r'%Y-%m-%d'),second_valid_saturday.strftime(r'%Y-%m-%d')]

    elif current_day_name == 'Sunday':
        first_valid_sunday = current_day - timedelta(days=2)
        second_valid_sunday = current_day - timedelta(days=3)
        return [first_valid_sunday.strftime(r'%Y-%m-%d'),second_valid_sunday.strftime(r'%Y-%m-%d')]



    elif current_day_name == 'Tuesday':
        first_valid_tuesday = current_day-timedelta(days=1)
        
        second_valid_tuesday = current_day - timedelta(days=4)

        return [first_valid_tuesday.strftime(r'%Y-%m-%d'),second_valid_tuesday.strftime(r'%Y-%m-%d')]

def calculate_porcentage ():
    global period_stocks
    prices_to_compare = trading_days()

    day_1 = prices_to_compare[0]
    day_2 = prices_to_compare[1]
        
    day_1_close = float(period_stocks[day_1]['4. close'])
    day_2_close = float(period_stocks[day_2]['4. close'])

    days_subtraction = day_1_close - day_2_close
    days_division = days_subtraction/day_2_close
    porcentage_result = days_division *100

    return porcentage_result.__round__(2)

   

current_day_check = trading_days()
current_day_state = current_day_check[0]


if current_day_state in period_stocks:
    if abs(calculate_porcentage()) >=5:

        try:        
            message = client.messages.create(

                body= f'''{stock_of_choice} is at {calculate_porcentage()}
                {relevant_news['stories'][0]['title']}
                {relevant_news['stories'][0]['url']}''',

                from_= '+12769001378',
                to = os.environ['PERSONAL_PHONE_NUM'] 

        

            



        )

        except IndexError:
            index_e_message = client.messages.create(

            body=f'{stock_of_choice} is at {calculate_porcentage()}!!',
            from_= '+12769001378',
            to= os.environ['PERSONAL_PHONE_NUM']
        )

    else:

        regular_message = client.messages.create(

            body=f'{stock_of_choice} is at {calculate_porcentage()}!!',
            from_= '+12769001378',
            to= os.environ['PERSONAL_PHONE_NUM']
        )


    
    


else:
    error_mesage = client.messages.create(

            body=f'Sorry bro API has NOT updated :]',
            from_= '+12769001378',
            to= os.environ['PERSONAL_PHONE_NUM']


    )

    




         




