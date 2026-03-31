# wa pandas program to draw a basic line plot with pandas and matplotlib.
# create a sample dataframe with year and sales columns
#     use plt.plot() to plot yaer vs sales
#     add axis labels and a title to the plot using plt.xlabel(),ylabel()and plt.title.
#     display the plot using plt.show.

import pandas as pd
import matplotlib.pyplot as plt

# Create a sample DataFrame
data = {
    'Year': [2018, 2019, 2020, 2021, 2022],
    'Sales': [150, 200, 250, 300, 350]
}

df = pd.DataFrame(data)

# Plot Year vs Sales
plt.plot(df['Year'], df['Sales'], marker='o')

# Add labels and title
plt.xlabel('Year')
plt.ylabel('Sales')
plt.title('Year vs Sales Line Plot')

# Display the plot
plt.show()