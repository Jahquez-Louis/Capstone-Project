#ISM2411 Capstone - Accounting Analysis
#Author : Jahquez Louis
#Date: December 7th, 2026

#Business Questions:
#1.What area are we spending the most money? What area are we spending the least? What is the possible importance?
#2.So we can help prepare for next year's budget, which departments spent the most money during 2025?
#3.Does the marketing team work seasonally or do they stay consistant throughout the year?

#AI Disclosure:
#I didnt mark all of the lines I used AI for but I did use AI. The lines of code that I used AI for were due to the
#fact that I was not quite sure what the right command was, how to correct preform an action (some still look more
#complicated than the ones we did in class), and I wanted to errors of some codes.

#Inspection

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/capstone_accounting.csv")
print(df.shape) #Tells me how many rows and columns there is which is (5000,8)
print(df.head()) #The header/columns of the dataset and what type it is
df.info()
print(df.isnull().sum())
print(df.describe()) #Tells me the min, max, mean, standard deviation and count of the data set

#Cleaning

df.columns = df.columns.str.lower().str.replace(" ", "_") #Standardizing makes it easier to type the columns and make changes

print(df.isnull().sum()) #This allows me to see any initial errors

df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
df["invoice_date"] = df["invoice_date"].replace(
    {"%B %d, %Y": "%m-%d-%Y", "%m/%d/%Y": "%m-%d-%Y"}
)
#I noticed the amounts being different at first and then I acknowledged that there were a variety of date formats aswell

df["vendor"] = df["vendor"].str.title() #Ensured that the format was the same. USED AI

df["expense_category"] = df["expense_category"].str.strip().str.title()

df["expense_category"] = df["expense_category"].replace(
    {"Office Suplies": "Office Supplies", "Sofware": "Software"}
)

df["department"].str.title()

df["amount"] = df["amount"].str.replace("$", "", regex=False)
df["amount"] = df["amount"].str.replace(",", "", regex=False)
df["amount"] = df["amount"].astype(float)
#This allowed me to standardize the amounts format and ensured they were floats and not strings

df = df[df["amount"] >= 0]
#From what I am looking at, I am looking at the accounts payable. Negative numbers are what is owed to us/what we overpaid so that should be assessed elsewhere.

print(f"Duplicate rows: {df.duplicated().sum()}")
df = df.drop_duplicates()
#Deleting duplicates

print(df.describe())


df.to_csv("data/clean_accounting.csv", index=False)
print("Saved clean_accounting.csv")

#Derived Columns

df["month"] = df["invoice_date"].dt.month
df["quarter"] = df["invoice_date"].dt.quarter

#Descrptive Summary

print("\nDescriptive stats (clean):")
print(df.describe()) #Making sure that the data is cleaned
print("\nAmount by Expense Category:")
amount_by_category = (
    df.groupby("expense_category", as_index=False)["amount"]
    .sum()
    .sort_values("amount", ascending=False) #USED AI. This helped me find data for one of my charts
)
print(amount_by_category) #Iam able to access that data

#Business Question #1:
# What area are we spending the most money? What area are we spending the least? What is the possible importance?

df = pd.read_csv("data/clean_accounting.csv")

x =["Software", "Consulting", "Equipment", "Marketing", "Travel", "Utilities", "Meals", "Office Supplies"]
y = [0, 1000000, 2000000, 3000000, 4000000, 5000000, 6000000, 7000000]

plt.figure(figsize=(8,7))
plt.bar(df['expense_category'], df['amount'],
        color = "#006747")
plt.title("Amount spent on each Expense Category")
plt.xlabel("Expense Categories")
plt.ylabel("Amount ($)")
plt.tight_layout()
plt.savefig("charts/2025_cost_of_expenses")

#We are spending the most money on software while we are not spending as much on office supplies and meals. This makes sense since those are not usually as
#expense. This helps me see that the business is either growing rapidly or it is a large company based off of the millions being spent yearly.
#Furthermore, this company could appear more tech heavy due to the importance of software which could tell us that it is a newer company or sells a tech related
#service.

#Business Question #2:
#Does the marketing team work seasonally or do they stay consistant throughout the year?

df = pd.read_csv("data/clean_accounting.csv", parse_dates=["invoice_date"])
df["month"] = df["invoice_date"].dt.month

marketing_monthly = (
    df[df["expense_category"] == "Marketing"]
    .groupby(df["month"], as_index=False)["amount"]
    .sum()
)
print(marketing_monthly)

x=["January", "Feburary", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
y=[0, 50000, 100000, 150000, 200000]

plt.figure(figsize=(6,5))
plt.plot(marketing_monthly['month'], marketing_monthly['amount'], marker="o", color="#CFC493", linewidth=2)
plt.title("Monthly Marketing Expense", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/monthly_marketing_trend.png", dpi=150)
plt.show()

#The Marketing expenses changes drasticaally throughout the year as it makes a major increase by the end of the year and it has a major dip in August. This shows that
#the winter months are a large promotional months for this company and can be implemented in any monthly budget the company may have. This can also show that we have identified
#when our services are in need throughout the year especially since we have more of a presence in the winter months compared to the spring and summer. This could also
#show an opportunity of having a stronger persence in the summer months unless this company is excusively winter.

#Business Question #3
#So we can help prepare for next year's budget, which departments spent the most money during 2025?

df = pd.read_csv("data/clean_accounting.csv")

amount_by_department = (
    df.groupby("department", as_index=False)["amount"]
    .sum()
    .sort_values("amount", ascending=False)
)
print(amount_by_department)

x =["Infomation Technology", "Marketing", "Finance", "Operations", "Sales", "Human Resources"]
y = [1000000, 2000000, 3000000, 4000000, 5000000]

plt.figure(figsize=(8,7))
plt.bar(amount_by_department['department'], amount_by_department['amount'],
        color = "#1FB8D0")
plt.title("Amount spent on each Department")
plt.xlabel("Department")
plt.ylabel("Amount ($ in Millions)")
plt.tight_layout()
plt.savefig("charts/2025_department_costs")

#The area that used the most amount of money was Infomation Technology and the department that used the least was Human Resources. This matches to the expense
#category since they spent a lot of money on software and equipment. This also shows the importance that marketing is overall to the company aswell. Standing in second place
#to IT, this further shows the importance that Marketing has on the company. Next year, they should continue to make sure IT is getting the money they need to
#preform and help the growth of the company. Now they will alo have a rough esimate of what the other departments will need and prevent them from being underfunded well into the year.

df.to_csv("data/clean_data.csv", index=False)
print("n\Capstone complete. Clean data saved to data/clean.csv")