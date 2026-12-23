import os
import pandas as pd

if not os.path.exists("library_transactions.csv"):
    open("library_transactions.csv", "w").write(
        "Transaction ID,Date,User ID,Book Title,Genre,Borrowing Duration (Days)\n"
        "T001,2026-01-05,U101,Dune,Sci-Fi,7\n"
        "T002,2026-01-12,U102,Atomic Habits,Self-Help,14\n"
        "T003,2026-01-18,U101,Dune,Sci-Fi,21\n"
    )
class LibraryDashboard:
    def load_data(self, file_path):
        self.df = pd.read_csv(file_path).dropna()
        self.df["Day"] = pd.to_datatime(self.df["Date"]).dt.day_name()
        print("Rows loaded:", len(self.df))

def calculate_statistics(self):
    book = self.df["Book Title"].mode()[0]
    avg = round(self.df["Borrowing Duration (Days)"].mean(),2)
    day =self.df["Day"].mode()[0]
    return book,avg,day 

def filter_transactions(self,condition):
    return self.df.query(condition)

def generate_report(self):
    book,avg,day=self.calculate_statistics()
    print("Most borrowed:", book)
    print("Average Days:", avg)
    print("Busiest Day:", day)

dash = LibraryDashboard()
dash.load_data("library_transactions.csv")
dash.generate_report()

print(dash.filter_transactions("Genre == 'Sci-Fi"))
