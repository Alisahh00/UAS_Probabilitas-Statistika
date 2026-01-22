import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Langkah 2: Membaca dataset
dataframe = pd.read_csv("Zomato-data-.csv")
print(dataframe.head())

# Langkah 3: Pembersihan dan Persiapan Data

# Fungsi untuk membersihkan kolom rating
def handleRate(value):
    value = str(value).split('/')
    value = value[0]
    return float(value)

# Terapkan fungsi ke kolom 'rate'
dataframe['rate'] = dataframe['rate'].apply(handleRate)
print(dataframe.head())

# Informasi dataframe
dataframe.info()

# Cek nilai null
print(dataframe.isnull().sum())

# Langkah 4: Eksplorasi Jenis Restoran

# Countplot jenis restoran
sns.countplot(x=dataframe['listed_in(type)'])
plt.xlabel("Type of restaurant")
plt.xticks(rotation=90)
plt.show()

# Total votes berdasarkan jenis restoran
grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes': grouped_data})
plt.plot(result, marker='o')
plt.xlabel('Type of restaurant')
plt.ylabel('Votes')
plt.xticks(rotation=90)
plt.show()

# Langkah 5: Restoran dengan votes terbanyak
max_votes = dataframe['votes'].max()
restaurant_with_max_votes = dataframe.loc[dataframe['votes'] == max_votes, 'name']

print("Restaurant(s) with the maximum votes:")
print(restaurant_with_max_votes)

# Langkah 6: Ketersediaan Pesanan Online
sns.countplot(x=dataframe['online_order'])
plt.show()

# Langkah 7: Analisis Distribusi Rating
plt.hist(dataframe['rate'], bins=5)
plt.title('Ratings Distribution')
plt.xlabel('Rating')
plt.ylabel('Frequency')
plt.show()

# Langkah 8: Perkiraan Biaya untuk Dua Orang
couple_data = dataframe['approx_cost(for two people)']
sns.countplot(x=couple_data)
plt.xticks(rotation=90)
plt.show()

# Langkah 9: Perbandingan Rating Online vs Offline
plt.figure(figsize=(6,6))
sns.boxplot(x='online_order', y='rate', data=dataframe)
plt.show()

# Langkah 10: Preferensi Mode Pesanan berdasarkan Jenis Restoran
pivot_table = dataframe.pivot_table(
    index='listed_in(type)',
    columns='online_order',
    aggfunc='size',
    fill_value=0
)

sns.heatmap(pivot_table, annot=True, cmap='YlGnBu', fmt='d')
plt.title('Heatmap')
plt.xlabel('Online Order')
plt.ylabel('Listed In (Type)')
plt.show()
