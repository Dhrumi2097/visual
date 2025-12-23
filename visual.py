import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class DataAnalyzer:
    def __init__(self):
        self.data = None
        self.last_plot = None
    def dataset(self):
        path = input("Enter the path of the dataset (CSV file): ")
        try:
            self.data = pd.read_csv(path)
            print("Dataset loaded successfully!")
        except Exception as e:
            print("Error loading dataset:", e)
    def data(self):
        if self.data is None:
            print("Load dataset first!")
            return

        print("\n-- Explore Data --")
        print("1. Display first 5 rows")
        print("2. Display last 5 rows")
        print("3. Display column names")
        print("4. Display data types")
        print("5. Display basic info")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print(self.data.head())
        elif choice == 2:
            print(self.data.tail())
        elif choice == 3:
            print(self.data.columns)
        elif choice == 4:
            print(self.data.dtypes)
        elif choice == 5:
            print(self.data.info())

    def missingdata(self):
        if self.data is None:
            print("Load dataset first!")
            return

        print("\nHandle Missing Data ")
        print("1. Display rows with missing values")
        print("2. Fill missing values with mean")
        print("3. Drop rows with missing values")
        print("4. Replace missing values with a specific value")

        choice = int(input("Enter your choice: "))

        if self.data.isnull().sum().sum() == 0:
            print("No missing values found in the dataset!\n")
            return

        if choice == 1:
            print(self.data[self.data.isnull().any(axis=1)])
        elif choice == 2:
            self.data.fillna(self.data.mean(numeric_only=True), inplace=True)
            print("Missing values filled with mean.")
        elif choice == 3:
            self.data.dropna(inplace=True)
            print("Rows with missing values dropped.")
        elif choice == 4:
            value = input("Enter value to replace missing data: ")
            self.data.fillna(value, inplace=True)
            print("Missing values replaced.")

  
    def statistics(self):
        if self.data is None:
            print("Load dataset first!")
            return
        print("\nDescriptive Statistics:")
        print(self.data.describe())

   
    def operations(self):
        if self.data is None:
            print("Load dataset first!")
            return

        print("\n-- DataFrame Operations --")
        print("1. Search")
        print("2. Sort")
        print("3. Filter")
        print("4. Aggregate")

        choice = int(input("Enter your choice: \n"))

        if choice == 1:
            column = input("Enter column name: ")
            value = input("Enter value to search: ")
            print(self.data[self.data[column].astype(str) == value])

        elif choice == 2:
            column = input("Enter column name to sort by: ")
            print(self.data.sort_values(by=column))

        elif choice == 3:
            column = input("Enter column name: ")
            value = input("Enter value to filter: ")
            print(self.data[self.data[column].astype(str) == value])

        elif choice == 4:
            column = input("Enter numeric column name: ")
            print("Sum:", self.data[column].sum())
            print("Mean:", self.data[column].mean())
            print("Count:", self.data[column].count())

    
    def visualization(self):
        if self.data is None:
            print("Load dataset first!")
            return

        print("\n-- Data Visualization --")
        print("1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")
            self.data.plot(kind='bar', x=x, y=y)
            self.last_plot = plt
            plt.show()

        elif choice == 2:
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")
            self.data.plot(kind='line', x=x, y=y)
            self.last_plot = plt
            plt.show()

        elif choice == 3:
            x = input("Enter x-axis column name: ")
            y = input("Enter y-axis column name: ")
            plt.scatter(self.data[x], self.data[y])
            plt.xlabel(x)
            plt.ylabel(y)
            self.last_plot = plt
            plt.show()
            print("Scatter plot displayed successfully!")

        elif choice == 4:
            column = input("Enter column name: ")
            self.data[column].value_counts().plot(kind='pie', autopct='%1.1f%%')
            self.last_plot = plt
            plt.show()

        elif choice == 5:
            column = input("Enter numeric column name: ")
            plt.hist(self.data[column])
            self.last_plot = plt
            plt.show()

        elif choice == 6:
            column = input("Enter numeric columns (comma separated): ").split(',')
            plt.stackplot(range(len(self.data)), *(self.data[c.strip()] for c in column))
            self.last_plot = plt
            plt.show()

    def  savevisual(self):
        if self.last_plot is None:
            print("No visualization to save!")
            return
        filename = input("Enter file name to save the plot (e.g., plot.png): ")
        self.last_plot.savefig(filename)
        print(f"Visualization saved as {filename} successfully!")

def main():
    analyzer = DataAnalyzer()

    while True:
        print("\n--------- Data Analysis & Visualization Program ---------")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            analyzer.dataset()
        elif choice == 2:
            analyzer.data()
        elif choice == 3:
            analyzer.operations()
        elif choice == 4:
            analyzer.missingdata()
        elif choice == 5:
            analyzer.statistics()
        elif choice == 6:
            analyzer.visualization()
        elif choice == 7:
            analyzer.savevisual()
        elif choice == 8:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice!")

main()