from iolConn import Iol
from y_finance import YF
import csv


# Open the CSV file
def get_ticker_and_ratios() :
    stocks = []
    iol = Iol("<>","<>")
    yf = YF()
    iol.gestionar() #get bearer
    csv_file_path = "ratios.csv"    
    with open(csv_file_path, 'r') as csv_file:
        # Create a CSV reader object
        csv_reader = csv.reader(csv_file)

        # Iterate through each row in the CSV file
        for row in csv_reader:
            # Each row is a list of values, and you can access each value by index
            foreingPrice = yf.get_current_price(row[0].lower())
            cedearPrice  = iol.get_cedear_price(str(row[0].lower()))
            cedearDPrice = iol.get_cedear_price(str(row[0].lower()+"d"))
            if (cedearDPrice == 0) :
                calculatedMEP =  0
            else :
                calculatedMEP = float(cedearPrice)/float(cedearDPrice) 

            ratio = row[1].split(":")
            new_stock = {row[0] : {'ratio'          : ratio[0],
                                   'foreingPrice'   : foreingPrice, 
                                    'cedearPrice'   : cedearPrice,
                                    'cedearDPrice'  : cedearDPrice,
                                    'calculatedMEP' : calculatedMEP}}
            stocks.append(new_stock)            
            # Do something with the values
        return stocks

stocks = get_ticker_and_ratios()
for stock in stocks:
    print(f"Ticker: {stock}")