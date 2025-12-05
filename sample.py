import pandas as pd
import numpy as np

# Load the TSV file (replace 'data.tsv' with your actual file path)
file_path = "data.tsv"  # Replace with the actual file path
df = pd.read_csv(file_path, sep="\t")

# Adding custom headers
df.columns = ["Device ID", "Customer ID", "Price", "Alerts", "City", "State"]

# Print a message if the dataset contains any missing values
missing_values = df.isnull().sum().sum()
if missing_values > 0:
    print("The dataset contains missing values.")

# Print the columns with the number of missing values
print("Missing values per column:")
print(df.isnull().sum())

# Handle invalid and missing values in the Price column
def clean_price(value):
    try:
        # Try to convert the value to a float
        return float(value) if isinstance(value, (int, float)) else float(value.replace('"', '').replace(',', '').strip())
    except (ValueError, AttributeError):
        return np.nan

df["Price"] = df["Price"].apply(clean_price)

# Fill missing or incompatible values in Price with the mean price
price_mean = df["Price"].mean()
df["Price"].fillna(price_mean, inplace=True)

# Drop rows with missing values in the Device ID or Customer ID column
df.dropna(subset=["Device ID", "Customer ID"], inplace=True)

# Calculate the total price of all devices
total_price = df["Price"].sum()
print(f"Total price of all devices: {total_price}")

# Show the total number of alarms from valid devices for each state
alarms_by_state = df.groupby("State")["Alerts"].sum()
print("Total number of alarms by state:")
print(alarms_by_state)

# Display the whole data (show the city only if all values are present)
if df["City"].isnull().sum() == 0:
    print("Dataset with City column:")
    print(df)
else:
    print("Dataset without City column:")
    print(df.drop(columns=["City"]))

# Display devices with more alarms than the mean
alerts_mean = df["Alerts"].mean()
devices_with_more_alarms = df[df["Alerts"] > alerts_mean]
print("Devices with more alarms than the mean:")
print(devices_with_more_alarms)
