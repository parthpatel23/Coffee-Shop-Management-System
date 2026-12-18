import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sys
from datetime import date
import os

# Data files live next to this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def data_file(name):
    return os.path.join(BASE_DIR, name)


#Function Of Main Menu

def menuset():
    ans = "y"
    while ans == "y" or ans == "Y":
        opt = ""
        print()
        print("`"*77)
        print("\t\t\tCOFFEE SHOP MANAGEMENT SYSTEM")
        print("`"*77)
        print("*"*77)
        print("                           WELCOME TO SKYBEAN CAFE")
        print("*"*77)
        print("--> 1. START THE BILLING PROCESS.")                               
        print("--> 2. ADD A NEW ITEM.")
        print("--> 3. REMOVE AN EXISTING ITEM.")
        print("--> 4. UPDATE PRICE FOR EXISTING ITEM.")
        print("--> 5. DATA VISUALIZATION.")
        print("--> 6. READ CSV FILE.")
        print("--> 7. EXIT.")
        print("*"*77)
        print()
        opt = input("Enter your Choice: ")
        print()
        if opt == "1":
            order()
        elif opt == "2":
            add()
        elif opt == "3":
            remove()
        elif opt == "4":
            update()
        elif opt == "5":
            visualization()
        elif opt == "6":
            read_csv()
        elif opt == "7":
            a = input("Do you want to exit? (y/n): ")
            if a == "y" or a == "Y":
                print("_"*77)
                print("                     THANKS FOR VISITING SKYBEAN CAFE")
                print("_"*77)
                sys.exit()
            else:
                print("Invalid command. Try again")
                continue
        else:
            b = input("Do you want to continue?: ")
            break

#Function to order item

def order():
        print("*"*77)
        print("                                    ORDER")
        print("*"*77)
        Customer_Name = input("Enter Customer's Name: ")
        Customer_Phone_Number = input("Enter Customer's Phone Number: ")
        DateOfPurchase = input("Enter Date Of Purchase: ")
        print("--> Showing Records Of Menu Details:")
        df6 = pd.read_csv(data_file("Menu.csv"),index_col = "SrNo")
        df7 = pd.DataFrame(df6)
        print(df7) 
        Item = input("Enter Item's Name: ")
        df = pd.read_csv(data_file("Menu.csv"))
        df = df.loc[df["Item"] == Item]
        I1=int(input("Enter Quantity Of Short: "))
        I2=int(input("Enter Quantity Of Tall: "))
        I3=int(input("Enter Quantity Of Grande: "))
        I4=int(input("Enter Quantity Of Venti: "))
        I5=int(input("Enter Quantity Of Solo: "))
        I6=int(input("Enter Quantity Of Doppio: "))
        df = pd.read_csv(data_file("Customer.csv"))
        x = df.index.max()+2
        new_row = pd.DataFrame([{"CustomerID":x,"CustomerName":Customer_Name,"CustomerPhoneNumber":Customer_Phone_Number,"Item":Item,"Short":I1,"Tall":I2,\
                        "Grande":I3,"Venti":I4,"Solo":I5,"Doppio":I6}])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(data_file("Customer.csv"), index = False)
        print("_"*77)
        print("                            ORDERED SUCCESSFULLY")
        print("_"*77)
        print(df)
        df = pd.read_csv(data_file("Menu.csv"))
        if I1 == 0:
            CostOfShort = 0
            cs1 = CostOfShort*I1
        else:
            CostOfShort = df.loc[df["Item"] == Item,"Short"].iloc[0]
            cs1 = CostOfShort*I1
        if I2 == 0:
            CostOfTall = 0
            cs2 = CostOfTall*I2
        else:
            CostOfTall = df.loc[df["Item"] == Item,"Tall"].iloc[0]
            cs2 = CostOfTall*I2
        if I3 == 0:
            CostOfGrande = 0
            cs3 = CostOfGrande*I3
        else:
            CostOfGrande = df.loc[df["Item"] == Item,"Grande"].iloc[0]
            cs3 = CostOfGrande*I3
        if I4 == 0:
            CostOfVenti = 0
            cs4 = CostOfVenti*I4
        else:
            CostOfVenti = df.loc[df["Item"] == Item,"Venti"].iloc[0]
            cs4 = CostOfVenti*I4
        if I5 == 0:
            CostOfSolo = 0
            cs5 = CostOfSolo*I5
        else:
            CostOfSolo = df.loc[df["Item"] == Item,"Solo"].iloc[0]
            cs5 = CostOfSolo*I5
        if I6 == 0:
            CostOfDoppio = 0
            cs6 = CostOfDoppio*I6
        else:
            CostOfDoppio = df.loc[df["Item"] == Item,"Doppio"].iloc[0]
            cs6 = CostOfDoppio*I6
        TotalCost = cs1 + cs2 + cs3 + cs4+ cs5 + cs6
        NumberOfItemPurchased = I1 + I2 + I3 + I4 + I5 + I6
        df1 = pd.read_csv(data_file("Transaction.csv"))
        new_row = pd.DataFrame([{"Item":Item,"CustomerName":Customer_Name,"DateOfPurchase":DateOfPurchase,"TotalCost":TotalCost,\
                        "NumberOfItemPurchased":NumberOfItemPurchased}])
        df1 = pd.concat([df1, new_row], ignore_index=True)
        df1.to_csv(data_file("Transaction.csv"),index = False)
        print(df1)
        print("-"*77)
        print("                                   BILL                                   ")
        print("-"*77)
        print("BILL DATE: ",DateOfPurchase)
        print("-"*77)
        print("Customer Name: ",Customer_Name)
        print("Item Name: ",Item)
        print("Number Of Items: ",NumberOfItemPurchased)
        print("Cost Of Short: ",CostOfShort)
        print("Cost Of Tall: ",CostOfTall)
        print("Cost Of Grande: ",CostOfGrande)
        print("Cost Of Venti: ",CostOfVenti)
        print("Cost Of Solo: ",CostOfSolo)
        print("Cost Of Doppio: ",CostOfDoppio)
        print("-"*77)
        print("TOTAL COST: ",TotalCost)
        print("-"*77)


#Function to add item
        
def add():
        print("*"*77)
        print("                                ADD NEW ITEM")
        print("*"*77)
        Item = input("Enter Item's Name: ")
        Short = int(input("Enter the price of Short you want of these Item: "))
        Tall = int(input("Enter the price of Tall you want of these Item: "))
        Grande = int(input("Enter the price of Grande you want of these Item: "))
        Venti = int(input("Enter the price of Venti you want of these Item: "))
        Solo = int(input("Enter the price of Solo you want of these Item: "))
        Doppio = int(input("Enter the quantity of Doppio you want of these Item: "))
        df1 = pd.read_csv(data_file("Menu.csv"))
        n = df1["SrNo"].count()
        df1.loc[n] = [df1.index.max()+2,Item,Short,Tall,Grande,Venti,Solo,Doppio]
        df1.to_csv(data_file("Menu.csv"),index = False)
        print("-"*77)
        print("                           ITEM ADDED SUCCESSFULLY")
        print("-"*77)
        print(df1)


#Function to remove item

def remove():
        print("*"*77)
        print("                           REMOVE ITEM")
        print("*"*77)
        df9 = pd.read_csv(data_file("Menu.csv"))
        df10 = pd.DataFrame(df9)
        print(df10)
        Item = input("Enter Item's Name You Want To Remove: ")
        df8 = pd.read_csv(data_file("Menu.csv"))
        df8 = df8.drop(df8[df8["Item"] == Item ].index)
        df8.to_csv(data_file("Menu.csv"),index = False)
        print("-"*77)
        print("                          ITEM REMOVED SUCCESSFULLY")
        print("-"*77)
        print(df8)


#Function to update price

def update():
        print("*"*77)
        print("                           UPDATE ITEM PRICE")
        print("*"*77)
        df14 = pd.read_csv(data_file("Menu.csv"))
        df15 = pd.DataFrame(df14)
        print(df15)
        SrNo = input("Enter Item's SrNo you want to update: ")
        Item = input("Enter Item's Name you want to update: ")
        x=df15.loc[df15["Item"] == Item ].index
        Short = int(input("Enter the price of Short you want to update: "))
        Tall = int(input("Enter the price of Tall you want to update: "))
        Grande = int(input("Enter the price of Grande you want to update: "))
        Venti = int(input("Enter the price of Venti you want to update: "))
        Solo = int(input("Enter the price of Solo you want to update: "))
        Doppio = int(input("Enter the quantity of Doppio you want to update: "))
        df15.loc[x] = [SrNo,Item,Short,Tall,Grande,Venti,Solo,Doppio]
        df15.to_csv(data_file("Menu.csv"),index = False)
        print("-"*77)
        print("                          MENU UPDATED SUCCESSFULLY")
        print("-"*77)
        print(df15)

        
#Function to visualize data

def visualization():
    while True:
        print("*"*77)
        print("                           VISUALIZING DATA")
        print("*"*77)
        print("--> 1. Read CSV file to create and display graphical representation of price of Short.")
        print("--> 2. Read CSV file to create and display graphical representation of price of Tall.")
        print("--> 3. Read CSV file to create and display graphical representation of price of Grande.")
        print("--> 4. Read CSV file to create and display graphical representation of price of Venti.")
        print("--> 5. Read CSV file to create and display graphical representation of price of Solo.")
        print("--> 6. Read CSV file to create and display graphical representation of price of Doppio.")
        print("--> 7. Read CSV file to create and display graphical representation of transaction history.")
        print("--> 8. Press 8 to go back.")
        ch = int(input("Enter your choice: "))
        if ch == 1:
           df = pd.read_csv(data_file("Menu.csv"))
           df = df[["Item","Short"]]
           df.plot("Item","Short",kind = "bar",color = "cyan")
           plt.xlabel("Name Of Items")
           plt.ylabel("Price Of Items")
           plt.title("Price Representation Of Items")
           plt.show()
        elif ch == 2:
           df = pd.read_csv(data_file("Menu.csv"))
           df = df[["Item","Tall"]]
           df.plot("Item","Tall",kind = "bar",color = "cyan")
           plt.xlabel("Name Of Items")
           plt.ylabel("Price Of Items")
           plt.title("Price Representation Of Items")
           plt.show()
        elif ch == 3:
           df = pd.read_csv(data_file("Menu.csv"))
           df = df[["Item","Grande"]]
           df.plot("Item","Grande",kind = "bar",color = "cyan")
           plt.xlabel("Name Of Items")
           plt.ylabel("Price Of Items")
           plt.title("Price Representation Of Items")
           plt.show()
        elif ch == 4:
           df = pd.read_csv(data_file("Menu.csv"))
           df = df[["Item","Venti"]]
           df.plot("Item","Venti",kind = "bar",color = "cyan")
           plt.xlabel("Name Of Items")
           plt.ylabel("Price Of Items")
           plt.title("Price Representation Of Items")
           plt.show()
        elif ch == 5:
           df = pd.read_csv(data_file("Menu.csv"))
           df = df[["Item","Solo"]]
           df.plot("Item","Solo",kind = "bar",color = "cyan")
           plt.xlabel("Name Of Items")
           plt.ylabel("Price Of Items")
           plt.title("Price Representation Of Items")
           plt.show()
        elif ch == 6:
           df = pd.read_csv(data_file("Menu.csv"))
           df = df[["Item","Doppio"]]
           df.plot("Item","Doppio",kind = "bar",color = "cyan")
           plt.xlabel("Name Of Items")
           plt.ylabel("Price Of Items")
           plt.title("Price Representation Of Items")
           plt.show()
        elif ch == 7:
           df = pd.read_csv(data_file("Transaction.csv"))
           df = df[["Item","NumberOfItemPurchased"]]
           df.plot("Item","NumberOfItemPurchased",kind = "bar",color = "cyan")
           plt.xlabel("Item Name")
           plt.ylabel("Number Of Item Purchased")
           plt.title("Number Of Items Purchased")
           plt.show()
        elif ch == 8:
            print("---------------------------------EXIT---------------------------------------")
            break
        else:
            print("_"*77)
            print("Check your input option\n Try again.....")
            print()
            continue


#Function to read csv

def read_csv():
    while True:
        print("*"*77)
        print("                           READ CSV FILES")
        print("*"*77)
        print("--> 1. Read CSV file to create and display dataframe of Menu details.")
        print("--> 2. Read CSV file to create and display dataframe of Customer details.")
        print("--> 3. Read CSV file to create and display dataframe of Transaction details.")
        print("--> 4. Press 4 to go back.")
        print("*"*77)
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("_"*77)
            print("--> Showing Records Of Menu Details:")
            print("_"*77)
            df2 = pd.read_csv(data_file("Menu.csv"),index_col = "SrNo")
            df3 = pd.DataFrame(df2)
            print(df3)
            print()
            print("------------------------FILE RETRIVED SUCCESSFULLY--------------------------")
            print()
        elif choice == 2:
            print("_"*77)
            print("--> Showing Records Of Customer Details:")
            print("_"*77)
            df4 = pd.read_csv(data_file("Customer.csv"),index_col = "CustomerID")
            df5 = pd.DataFrame(df4)
            print(df5)
            print()
            print("------------------------FILE RETRIVED SUCCESSFULLY--------------------------")    
            print()
        elif choice == 3:
            print("_"*77)
            print("--> Showing Records Of Transaction Details:")
            print("_"*77)
            df11 = pd.read_csv(data_file("Transaction.csv"),index_col = "Item")
            df12 = pd.DataFrame(df11)
            print(df12)
            print()
            print("------------------------FILE RETRIVED SUCCESSFULLY--------------------------")
            print()
        elif choice == 4:
            print("---------------------------------EXIT---------------------------------------")
            break
        else:
            print("_"*77)
            print("Check your input option\n Try again.....")
            print()
            continue


#To run the program

if __name__ == "__main__":
    menuset()
