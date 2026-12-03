#Run "pip install yfinance" in a terminal

import yfinance as yf

while (True):

    print("")
    print("")
    print("__________________________________________________________________________")
    print("")
    print("")
    

    thislist = ["MSFT","AMD","NVDA","TSLA","RIVN","RIOT","AAPL","GOOGL","WMT","AMZN"]

    print("Stocks:")
    print(thislist[0])
    print(thislist[1])
    print(thislist[2])
    print(thislist[3])
    print(thislist[4])
    print(thislist[5])
    print(thislist[6])
    print(thislist[7])
    print(thislist[8])
    print(thislist[9])

    comp = input("Chose a stock: ")

    stock = yf.Ticker(str(comp))
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print("GOOGL Current Price:", current_price)