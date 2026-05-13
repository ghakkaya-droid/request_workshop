from fonksiyonlar import calling_stock
import time

list_stock = ["BTC", "ETH", "SOL", "XRP", "DOGE","AAAA"]

print ("PROGRAM STARTED")
print ("="*60)
len_list = len(list_stock)
hist_data =[]
for i in range(len_list):
     hist_data.append(list_stock[i])
for i in range(len_list,len_list*2):
     data = calling_stock(list_stock[i-len_list])
     if data == None:
        hist_data.append(None)
     else:
        hist_data.append(data[1])
     
while True:
    for index,i in enumerate(list_stock):
            current_data = calling_stock(i)
            if current_data == None:
                print("There is no such a symbol")
                hist_data[index]= None
                hist_data[(index+len_list)]=None
            else:
                delta = round(current_data[1] - float(hist_data[index+len_list]),2)
                print(f"{hist_data[index]} = Updated Price: {current_data[1]} | Previous Price: {hist_data[(index+len_list)]} | Delta= {delta}")
                hist_data[index]= current_data[0]
                hist_data[(index+len_list)] = current_data[1]

    print("="*60)
    time.sleep(5)
    