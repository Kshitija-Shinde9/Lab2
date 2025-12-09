from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData
from os import path
import stock_data


def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "3", "4", "5", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Stock Analyzer ---")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")


def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "3", "4", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Manage Stocks ---")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")


def add_stock(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Add Stock ---")
        symbol = input("Enter Ticker Symbol: ").upper()
        name = input("Enter Company Name: ")
        shares = float(input("Enter Number of Shares: "))
        new_stock = Stock(symbol, name, shares)
        stock_list.append(new_stock)
        sortStocks(stock_list)
        option = input("Stock Added - Enter to Add Another Stock or 0 to Stop: ")


def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares ---")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Exit Update Shares")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Update Shares ---")
            print("1 - Buy Shares")
            print("2 - Sell Shares")
            print("0 - Exit Update Shares")
            option = input("Enter Menu Option: ")
        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)


def buy_stock(stock_list):
    clear_screen()
    print("Buy Shares ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol + " ", end="")
    print("]")
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
        input("Press Enter to Continue")
        return
    symbol = input("Which stock do you want to buy?: ").upper()
    found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            found = True
            shares = float(input("How many shares do you want to buy?: "))
            stock.buy(shares)
            print(f"Bought {shares} shares of {symbol}")
            break
    if not found:
        print("Stock not found in portfolio.")
    input("Press Enter to Continue")


def sell_stock(stock_list):
    clear_screen()
    print("Sell Shares ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol + " ", end="")
    print("]")
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
        input("Press Enter to Continue")
        return
    symbol = input("Which stock do you want to sell?: ").upper()
    found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            found = True
            shares = float(input("How many shares do you want to sell?: "))
            stock.sell(shares)
            print(f"Sold {shares} shares of {symbol}")
            break
    if not found:
        print("Stock not found in portfolio.")
    input("Press Enter to Continue")


def delete_stock(stock_list):
    clear_screen()
    print("Delete Stock ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol + " ", end="")
    print("]")
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
        input("Press Enter to Continue")
        return
    symbol = input("Which stock do you want to delete?: ").upper()
    found = False
    for i, stock in enumerate(stock_list):
        if stock.symbol == symbol:
            found = True
            del stock_list[i]
            print(f"Stock {symbol} deleted.")
            break
    if not found:
        print("Stock not found in portfolio.")
    input("Press Enter to Continue")


def list_stocks(stock_list):
    clear_screen()
    print("Stock List ----")
    print("SYMBOL".ljust(10) + "NAME".ljust(20) + "SHARES")
    print("=" * 40)
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
    else:
        for stock in stock_list:
            print(stock.symbol.ljust(10) + stock.name.ljust(20) + str(stock.shares))
    input("Press Enter to Continue")


def add_stock_data(stock_list):
    clear_screen()
    print("Add Daily Stock Data ----")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol + " ", end="")
    print("]")
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
        input("Press Enter to Continue")
        return
    symbol = input("Which stock do you want to use?: ").upper()
    found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            found = True
            print(f"Ready to add data for: {symbol}")
            print("Enter Data Separated by Commas - Do Not use Spaces")
            print("Enter a Blank Line to Quit")
            print("Enter Date,Price,Volume")
            print("Example: 8/28/20,47.85,10550")
            while True:
                data_input = input("Enter Date,Price,Volume: ")
                if data_input == "":
                    break
                try:
                    parts = data_input.split(",")
                    date = datetime.strptime(parts[0], "%m/%d/%y")
                    price = float(parts[1])
                    volume = float(parts[2])
                    daily_data = DailyData(date, price, volume)
                    stock.add_data(daily_data)
                    print("Data added successfully.")
                except Exception as e:
                    print(f"Invalid input format. Please try again. Error: {e}")
            sortDailyData(stock_list)
            break
    if not found:
        print("Stock not found in portfolio.")
        input("Press Enter to Continue")


def display_report(stock_list):
    clear_screen()
    print("Stock Report ---")
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
    else:
        for stock in stock_list:
            print(f"\nReport for: {stock.symbol} {stock.name}")
            print(f"Shares: {stock.shares}")
            if len(stock.DataList) == 0:
                print("*** No daily history.")
            else:
                sortDailyData(stock_list)
                count = 0
                price_total = 0.0
                volume_total = 0
                low_price = float('inf')
                high_price = 0.0
                low_date = None
                high_date = None
                
                for daily_data in stock.DataList:
                    count += 1
                    price_total += daily_data.close
                    volume_total += daily_data.volume
                    if daily_data.close < low_price:
                        low_price = daily_data.close
                        low_date = daily_data.date
                    if daily_data.close > high_price:
                        high_price = daily_data.close
                        high_date = daily_data.date
                
                avg_price = price_total / count
                
                print(f"- Date -      - Price -     - Volume -")
                print("=" * 45)
                for daily_data in stock.DataList:
                    print(f"{daily_data.date.strftime('%m/%d/%y')}      ${daily_data.close:,.2f}       {int(daily_data.volume):,}")
                
                print("-" * 45)
                print(f"Summary:")
                print(f"  Total Records: {count}")
                print(f"  Average Price: ${avg_price:,.2f}")
                print(f"  Total Volume: {int(volume_total):,}")
                print(f"  Lowest Price: ${low_price:,.2f} on {low_date.strftime('%m/%d/%y')}")
                print(f"  Highest Price: ${high_price:,.2f} on {high_date.strftime('%m/%d/%y')}")
                
                if len(stock.DataList) >= 2:
                    first_price = stock.DataList[0].close
                    last_price = stock.DataList[-1].close
                    change = last_price - first_price
                    change_percent = (change / first_price) * 100
                    profit_loss = change * stock.shares
                    print(f"  Price Change: ${change:,.2f} ({change_percent:,.2f}%)")
                    if profit_loss >= 0:
                        print(f"  Profit on {stock.shares} shares: ${profit_loss:,.2f}")
                    else:
                        print(f"  Loss on {stock.shares} shares: ${profit_loss:,.2f}")
    
    print("\n--- Report Complete ---")
    input("Press Enter to Continue")


def display_chart(stock_list):
    clear_screen()
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol + " ", end="")
    print("]")
    if len(stock_list) == 0:
        print("No stocks in portfolio.")
        input("Press Enter to Continue")
        return
    symbol = input("Which stock do you want to use?: ").upper()
    found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            found = True
            if len(stock.DataList) == 0:
                print("No data available for this stock.")
            else:
                display_stock_chart(stock_list, symbol)
            break
    if not found:
        print("Stock not found in portfolio.")
    input("Press Enter to Continue")


def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Exit Manage Data")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "3", "4", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Manage Data ---")
            print("1 - Save Data to Database")
            print("2 - Load Data from Database")
            print("3 - Retrieve Data from Web")
            print("4 - Import from CSV File")
            print("0 - Exit Manage Data")
            option = input("Enter Menu Option: ")
        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("--- Data Saved to Database ---")
            input("Press Enter to Continue")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("--- Data Loaded from Database ---")
            input("Press Enter to Continue")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)


def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieving Stock Data from Yahoo! Finance ---")
    if len(stock_list) == 0:
        print("No stocks in portfolio. Add stocks first.")
        input("Press Enter to Continue")
        return
    print("This will retrieve data from all stocks in your stock list.")
    dateStart = input("Enter starting date: (MM/DD/YY): ")
    dateEnd = input("Enter ending date: (MM/DD/YY): ")
    try:
        recordCount = stock_data.retrieve_stock_web(dateStart, dateEnd, stock_list)
        sortDailyData(stock_list)
        print(f"Records Retrieved: {recordCount}")
    except Exception as e:
        print(f"Error retrieving data: {e}")
        print("Make sure Chrome Driver is in your PATH.")
    input("Press Enter to Continue")


def import_csv(stock_list):
    clear_screen()
    print("Import CSV file from Yahoo! Finance ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol + " ", end="")
    print("]")
    if len(stock_list) == 0:
        print("No stocks in portfolio. Add stocks first.")
        input("Press Enter to Continue")
        return
    symbol = input("Which stock do you want to use?: ").upper()
    found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            found = True
            filename = input("Enter filename: ")
            try:
                stock_data.import_stock_web_csv(stock_list, symbol, filename)
                sortDailyData(stock_list)
                print("CSV File Imported")
            except Exception as e:
                print(f"Error importing file: {e}")
            break
    if not found:
        print("Stock not found in portfolio.")
    input("Press Enter to Continue")


def main():
    if path.exists("stocks.db") == False:
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)


if __name__ == "__main__":
    main()
