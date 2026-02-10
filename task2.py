import pandas as pd
import numpy as np
import seaborn as sns
# Load the CSV file
file_path = "/home/tranzmeo/Downloads/hassan_1_0_0.csv"
df = pd.read_csv(file_path)
df['time'] = pd.to_datetime(df['time'])
print(df.info())
df['time'] = pd.to_datetime(df['time'])
df = df.set_index('time')

# Calculate events per hour
events_per_hour = df.resample('h').size()

print("no of event per hour is ")
print(events_per_hour)

# binsize<3.14

filtered_df = df[df['binsize'] <= 3.14]
print("the filtered binsize")
print(filtered_df)

#interpolated data for 10 sec
interpolated_df = df.resample('10S').interpolate(method='linear')
print("interpolated data")
print(interpolated_df)

#series = pd.read_csv(file_path)
#upsampled = series.resample('10S')
#interpolated = upsampled.interpolate(method='spline', order=2)
#print(interpolated.head(32))
#interpolated.plot()
#pyplot.show()

import matplotlib.pyplot as plt

# histogram


plt.figure(figsize=(10,6)) # Optional: Adjusts the size of the plot
sns.histplot(data=df, x='binsize', y='146')

# Add titles and labels
#plt.title('Distribution of Binsize')
#plt.xlabel('Binsize Value')
#plt.ylabel('Frequency (Count)')
plt.show()


x = df['binsize']
plt.subplot(2,3,2)
plt.scatter(x, df['154'])
plt.title('154 against binsize')
plt.subplot(2,3,3)
plt.scatter(x, df['145'])
plt.title('145 against binsize')
#plt.subplot(2,3,3)
#plt.scatter(x, df['146'])
#plt.title('146 against binsize')
plt.show()

#fig, axs = plt.subplots(figsize =(2,3,4))

#axs.hist(x, df['146'])
#plt.show()

co_mtx = data.corr(numeric_only=True)

# Print correlation matrix
print(co_mtx)

# Plot correlation heatmap
sns.heatmap(co_mtx, cmap="YlGnBu", annot=True)

# Display heatmap
plt.show()