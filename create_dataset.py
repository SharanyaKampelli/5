import pandas as pd
import numpy as np

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": np.random.randint(1000, 5000, 6),
    "Profit": np.random.randint(500, 2000, 6)
}

df = pd.DataFrame(data)

df.to_excel("dashboard_data.xlsx", index=False)

print("Dashboard dataset created successfully")