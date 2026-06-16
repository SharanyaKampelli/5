import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("dashboard_data.xlsx")

print(df)

# Sales chart
df.plot(x="Month", y="Sales", kind="bar", title="Monthly Sales")

plt.show()

# Profit chart
df.plot(x="Month", y="Profit", kind="line", title="Monthly Profit")

plt.show()

print("Dashboard generated successfully")