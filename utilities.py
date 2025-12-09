import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from os import system, name

def clear_screen():
    if name == "nt":
        _ = system('cls')
    else:
        _ = system('clear')

def sortStocks(stock_list):
    stock_list.sort(key=lambda stock: stock.symbol)

def sortDailyData(stock_list):
    for stock in stock_list:
        stock.DataList.sort(key=lambda daily_data: daily_data.date)

def display_stock_chart(stock_list, symbol):
    for stock in stock_list:
        if stock.symbol == symbol:
            dates = []
            prices = []
            for daily_data in stock.DataList:
                dates.append(daily_data.date)
                prices.append(daily_data.close)
            
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(dates, prices, color='blue')
            ax.set_title(stock.name)
            ax.set_xlabel('Date')
            ax.set_ylabel('Price')
            
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
            ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
            
            ax.format_xdata = mdates.DateFormatter('%d-%b-%Y')
            ax.format_ydata = lambda y: f'${y:.2f}'
            
            plt.xticks(rotation=45, fontsize=9)
            plt.tight_layout()
            plt.show()
            break
