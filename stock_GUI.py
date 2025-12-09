from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import csv
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData


class StockApp:
    def __init__(self):
        self.stock_list = []
        if path.exists("stocks.db") == False:
            stock_data.create_database()

        self.root = Tk()
        self.root.title("Stock Manager")
        self.root.geometry("800x600")

        self.menubar = Menu(self.root)

        self.fileMenu = Menu(self.menubar, tearoff=0)
        self.fileMenu.add_command(label="Load Data", command=self.load)
        self.fileMenu.add_command(label="Save Data", command=self.save)
        self.fileMenu.add_separator()
        self.fileMenu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=self.fileMenu)

        self.webMenu = Menu(self.menubar, tearoff=0)
        self.webMenu.add_command(label="Scrape Data from Yahoo! Finance", command=self.scrape_web_data)
        self.webMenu.add_command(label="Import CSV from Yahoo! Finance", command=self.importCSV_web_data)
        self.menubar.add_cascade(label="Web", menu=self.webMenu)

        self.chartMenu = Menu(self.menubar, tearoff=0)
        self.chartMenu.add_command(label="Display Chart", command=self.display_chart)
        self.menubar.add_cascade(label="Chart", menu=self.chartMenu)

        self.root.config(menu=self.menubar)

        self.headingLabel = Label(self.root, text="Select a Stock to View Details", font=("Arial", 14, "bold"))
        self.headingLabel.pack(pady=10)

        self.mainFrame = Frame(self.root)
        self.mainFrame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.leftFrame = Frame(self.mainFrame, width=150)
        self.leftFrame.pack(side=LEFT, fill=Y, padx=(0, 10))

        self.stockListLabel = Label(self.leftFrame, text="Stock List", font=("Arial", 10, "bold"))
        self.stockListLabel.pack()

        self.stockList = Listbox(self.leftFrame, height=15, width=15)
        self.stockList.pack(fill=Y, expand=True)
        self.stockList.bind("<<ListboxSelect>>", self.update_data)

        self.stockScrollbar = Scrollbar(self.leftFrame)
        self.stockScrollbar.pack(side=RIGHT, fill=Y)
        self.stockList.config(yscrollcommand=self.stockScrollbar.set)
        self.stockScrollbar.config(command=self.stockList.yview)

        self.rightFrame = Frame(self.mainFrame)
        self.rightFrame.pack(side=RIGHT, fill=BOTH, expand=True)

        self.notebook = ttk.Notebook(self.rightFrame)
        self.notebook.pack(fill=BOTH, expand=True)

        self.mainTab = Frame(self.notebook)
        self.notebook.add(self.mainTab, text="Manage Stock")

        self.addStockFrame = LabelFrame(self.mainTab, text="Add Stock", padx=10, pady=10)
        self.addStockFrame.pack(fill=X, padx=10, pady=10)

        Label(self.addStockFrame, text="Symbol:").grid(row=0, column=0, sticky=W)
        self.addSymbolEntry = Entry(self.addStockFrame, width=15)
        self.addSymbolEntry.grid(row=0, column=1, padx=5)

        Label(self.addStockFrame, text="Name:").grid(row=0, column=2, sticky=W)
        self.addNameEntry = Entry(self.addStockFrame, width=20)
        self.addNameEntry.grid(row=0, column=3, padx=5)

        Label(self.addStockFrame, text="Shares:").grid(row=0, column=4, sticky=W)
        self.addSharesEntry = Entry(self.addStockFrame, width=10)
        self.addSharesEntry.grid(row=0, column=5, padx=5)

        self.addStockButton = Button(self.addStockFrame, text="Add Stock", command=self.add_stock)
        self.addStockButton.grid(row=0, column=6, padx=10)

        self.updateSharesFrame = LabelFrame(self.mainTab, text="Update Shares", padx=10, pady=10)
        self.updateSharesFrame.pack(fill=X, padx=10, pady=10)

        Label(self.updateSharesFrame, text="Shares:").grid(row=0, column=0, sticky=W)
        self.updateSharesEntry = Entry(self.updateSharesFrame, width=15)
        self.updateSharesEntry.grid(row=0, column=1, padx=5)

        self.buyButton = Button(self.updateSharesFrame, text="Buy Shares", command=self.buy_shares)
        self.buyButton.grid(row=0, column=2, padx=5)

        self.sellButton = Button(self.updateSharesFrame, text="Sell Shares", command=self.sell_shares)
        self.sellButton.grid(row=0, column=3, padx=5)

        self.deleteFrame = LabelFrame(self.mainTab, text="Delete Stock", padx=10, pady=10)
        self.deleteFrame.pack(fill=X, padx=10, pady=10)

        self.deleteButton = Button(self.deleteFrame, text="Delete Selected Stock", command=self.delete_stock)
        self.deleteButton.pack()

        self.historyTab = Frame(self.notebook)
        self.notebook.add(self.historyTab, text="History")

        self.dailyDataList = Text(self.historyTab, height=20, width=60)
        self.dailyDataList.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.historyScrollbar = Scrollbar(self.historyTab)
        self.historyScrollbar.pack(side=RIGHT, fill=Y)
        self.dailyDataList.config(yscrollcommand=self.historyScrollbar.set)
        self.historyScrollbar.config(command=self.dailyDataList.yview)

        self.reportTab = Frame(self.notebook)
        self.notebook.add(self.reportTab, text="Report")

        self.stockReport = Text(self.reportTab, height=20, width=60)
        self.stockReport.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.reportScrollbar = Scrollbar(self.reportTab)
        self.reportScrollbar.pack(side=RIGHT, fill=Y)
        self.stockReport.config(yscrollcommand=self.reportScrollbar.set)
        self.reportScrollbar.config(command=self.stockReport.yview)

        self.root.mainloop()

    def load(self):
        self.stockList.delete(0, END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END, stock.symbol)
        messagebox.showinfo("Load Data", "Data Loaded")

    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data", "Data Saved")

    def update_data(self, evt):
        if self.stockList.curselection():
            self.display_stock_data()

    def display_stock_data(self):
        if not self.stockList.curselection():
            return
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
                self.dailyDataList.delete("1.0", END)
                self.stockReport.delete("1.0", END)

                self.dailyDataList.insert(END, "- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END, "=" * 40 + "\n")

                sortDailyData(self.stock_list)

                for daily_data in stock.DataList:
                    row = daily_data.date.strftime("%m/%d/%y") + "   " + '${:0,.2f}'.format(daily_data.close) + "   " + "{:,}".format(int(daily_data.volume)) + "\n"
                    self.dailyDataList.insert(END, row)

                self.stockReport.insert(END, f"Stock Report for {stock.symbol}\n")
                self.stockReport.insert(END, "=" * 40 + "\n\n")
                self.stockReport.insert(END, f"Company: {stock.name}\n")
                self.stockReport.insert(END, f"Shares Owned: {stock.shares}\n\n")

                if len(stock.DataList) == 0:
                    self.stockReport.insert(END, "*** No daily history available.\n")
                else:
                    count = len(stock.DataList)
                    price_total = sum(d.close for d in stock.DataList)
                    volume_total = sum(d.volume for d in stock.DataList)
                    avg_price = price_total / count

                    low_data = min(stock.DataList, key=lambda d: d.close)
                    high_data = max(stock.DataList, key=lambda d: d.close)

                    self.stockReport.insert(END, f"Total Records: {count}\n")
                    self.stockReport.insert(END, f"Average Price: ${avg_price:,.2f}\n")
                    self.stockReport.insert(END, f"Total Volume: {int(volume_total):,}\n\n")
                    self.stockReport.insert(END, f"Lowest Price: ${low_data.close:,.2f} on {low_data.date.strftime('%m/%d/%y')}\n")
                    self.stockReport.insert(END, f"Highest Price: ${high_data.close:,.2f} on {high_data.date.strftime('%m/%d/%y')}\n\n")

                    if len(stock.DataList) >= 2:
                        first_price = stock.DataList[0].close
                        last_price = stock.DataList[-1].close
                        change = last_price - first_price
                        change_percent = (change / first_price) * 100
                        profit_loss = change * stock.shares

                        self.stockReport.insert(END, f"Price Change: ${change:,.2f} ({change_percent:,.2f}%)\n")
                        if profit_loss >= 0:
                            self.stockReport.insert(END, f"Profit on {stock.shares} shares: ${profit_loss:,.2f}\n")
                        else:
                            self.stockReport.insert(END, f"Loss on {stock.shares} shares: ${profit_loss:,.2f}\n")

                break

    def add_stock(self):
        symbol = self.addSymbolEntry.get().upper()
        name = self.addNameEntry.get()
        shares_str = self.addSharesEntry.get()

        if not symbol or not name or not shares_str:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        try:
            shares = float(shares_str)
        except ValueError:
            messagebox.showerror("Error", "Invalid shares value")
            return

        new_stock = Stock(symbol, name, shares)
        self.stock_list.append(new_stock)
        sortStocks(self.stock_list)

        self.stockList.delete(0, END)
        for stock in self.stock_list:
            self.stockList.insert(END, stock.symbol)

        self.addSymbolEntry.delete(0, END)
        self.addNameEntry.delete(0, END)
        self.addSharesEntry.delete(0, END)

        messagebox.showinfo("Stock Added", f"{symbol} has been added to your portfolio")

    def buy_shares(self):
        if not self.stockList.curselection():
            messagebox.showerror("Error", "Please select a stock first")
            return
        shares_str = self.updateSharesEntry.get()
        if not shares_str:
            messagebox.showerror("Error", "Please enter number of shares")
            return
        try:
            shares = float(shares_str)
        except ValueError:
            messagebox.showerror("Error", "Invalid shares value")
            return

        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(shares)
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
                break
        self.display_stock_data()
        messagebox.showinfo("Buy Shares", f"Purchased {shares} shares of {symbol}")
        self.updateSharesEntry.delete(0, END)

    def sell_shares(self):
        if not self.stockList.curselection():
            messagebox.showerror("Error", "Please select a stock first")
            return
        shares_str = self.updateSharesEntry.get()
        if not shares_str:
            messagebox.showerror("Error", "Please enter number of shares")
            return
        try:
            shares = float(shares_str)
        except ValueError:
            messagebox.showerror("Error", "Invalid shares value")
            return

        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                if shares > stock.shares:
                    messagebox.showerror("Error", "Cannot sell more shares than you own")
                    return
                stock.sell(shares)
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
                break
        self.display_stock_data()
        messagebox.showinfo("Sell Shares", f"Sold {shares} shares of {symbol}")
        self.updateSharesEntry.delete(0, END)

    def delete_stock(self):
        if not self.stockList.curselection():
            messagebox.showerror("Error", "Please select a stock first")
            return
        symbol = self.stockList.get(self.stockList.curselection())
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {symbol}?")
        if confirm:
            for i, stock in enumerate(self.stock_list):
                if stock.symbol == symbol:
                    del self.stock_list[i]
                    break
            self.stockList.delete(0, END)
            for stock in self.stock_list:
                self.stockList.insert(END, stock.symbol)
            self.headingLabel['text'] = "Select a Stock to View Details"
            self.dailyDataList.delete("1.0", END)
            self.stockReport.delete("1.0", END)
            messagebox.showinfo("Stock Deleted", f"{symbol} has been removed from your portfolio")

    def scrape_web_data(self):
        if len(self.stock_list) == 0:
            messagebox.showerror("Error", "Please add stocks to your portfolio first")
            return
        dateFrom = simpledialog.askstring("Starting Date", "Enter Starting Date (m/d/yy)")
        if not dateFrom:
            return
        dateTo = simpledialog.askstring("Ending Date", "Enter Ending Date (m/d/yy)")
        if not dateTo:
            return
        try:
            recordCount = stock_data.retrieve_stock_web(dateFrom, dateTo, self.stock_list)
            sortDailyData(self.stock_list)
            self.display_stock_data()
            messagebox.showinfo("Get Data From Web", f"Data Retrieved - {recordCount} records added")
        except Exception as e:
            messagebox.showerror("Cannot Get Data from Web", f"Check Path for Chrome Driver\nError: {e}")

    def importCSV_web_data(self):
        if not self.stockList.curselection():
            messagebox.showerror("Error", "Please select a stock first")
            return
        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(title="Select " + symbol + " File to Import", filetypes=[('Yahoo Finance! CSV', '*.csv')])
        if filename != "":
            try:
                stock_data.import_stock_web_csv(self.stock_list, symbol, filename)
                sortDailyData(self.stock_list)
                self.display_stock_data()
                messagebox.showinfo("Import Complete", symbol + " Import Complete")
            except Exception as e:
                messagebox.showerror("Import Error", f"Error importing file: {e}")

    def display_chart(self):
        if not self.stockList.curselection():
            messagebox.showerror("Error", "Please select a stock first")
            return
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                if len(stock.DataList) == 0:
                    messagebox.showerror("Error", "No data available for this stock")
                    return
                break
        display_stock_chart(self.stock_list, symbol)


def main():
    app = StockApp()


if __name__ == "__main__":
    main()
