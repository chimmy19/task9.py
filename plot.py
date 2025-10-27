
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('temperature_data.csv')

print(data)
plt.plot(data['Day'], data['Temperature'], marker='o', linestyle='-', color='blue', linewidth=2)
plt.xlabel('Day')
plt.ylabel('Temperature (°C)')
plt.title('weekiy_temperature_variation')

plt.grid(True)
plt.savefig('temperature_plot.png')
plt.show()
