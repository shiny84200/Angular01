import pandas as pd
import numpy as np

# Sample data in TSV format
data = """
deviceid	customerid	price	alerts	location	state
1	11	100	14	Bengaluru	KA
2	22	"200"	25	Mysuru	KA
3	33	300	6		AP
4	44	ten	7	Chennai	TN
5		250	8	Hubballi	KA
	66	600	9	Bidar	KA
7	77		7	Belgavi	KA
"""

# Load the data into a pandas DataFrame
from io import StringIO
df = pd.read_csv(StringIO(data), sep="\t", header=0)

# Add custom headers
df.columns = ['Device ID', 'Customer ID', 'Price', 'Alerts', 'City', 'State']

# Step 1: Print a message if the dataset contains any missing values
missing_values = df.isnull().sum()
if missing_values.sum() > 0:
    print("The dataset contains missing values.")
    print("Columns with missing values:")
    print(missing_values)
else:
    print("The dataset has no missing values.")

# Step 2: Handle incompatible or invalid values in the 'Price' column
# Convert 'Price' to numeric, coercing invalid values (e.g., 'ten') to NaN
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# Fill missing or invalid 'Price' values with the mean price
mean_price = df['Price'].mean()
df['Price'].fillna(mean_price, inplace=True)

# Step 3: Drop rows where 'Device ID' or 'Customer ID' is missing
df.dropna(subset=['Device ID', 'Customer ID'], inplace=True)

# Step 4: Find the total price of all the devices
total_price = df['Price'].sum()
print(f"The total price of all devices is: {total_price}")

# Step 5: Show the total number of alarms from valid devices from each state
alerts_by_state = df.groupby('State')['Alerts'].sum()
print("\nTotal number of alarms from valid devices by state:")
print(alerts_by_state)

# Step 6: Display the whole data (show the city only if all the values are present)
if df['City'].isnull().sum() == 0:
    print("\nDisplaying entire data (all city values are present):")
    print(df)
else:
    print("\nCity column has missing values. Displaying data without the 'City' column:")
    print(df.drop(columns=['City']))

# Step 7: Display devices with more alarms than the mean
mean_alerts = df['Alerts'].mean()
devices_with_more_alerts = df[df['Alerts'] > mean_alerts]
print("\nDevices with more alarms than the mean:")
print(devices_with_more_alerts)
