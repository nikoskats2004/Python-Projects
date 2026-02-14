import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ορισμός του ονόματος του αρχείου
file_name = "finance_liquor_sales.csv"

# 1. Φόρτωση του συνόλου δεδομένων
df = pd.read_csv(file_name)

# ==============================================================================
# DATA PREP: Εξαγωγή & Καθαρισμός
# ==============================================================================

# Μετατροπή της στήλης 'date' σε τύπο datetime
df['date'] = pd.to_datetime(df['date'])

# Φιλτράρισμα των δεδομένων για το χρονικό διάστημα 2016-2019
df_filtered = df[(df['date'].dt.year >= 2016) & (df['date'].dt.year <= 2019)].copy()

# Διαχείριση ελλιπών τιμών (NaN) σε κρίσιμες στήλες
df_filtered.dropna(subset=[
    'zip_code', 'item_description', 'store_name', 'bottles_sold', 'sale_dollars'
], inplace=True)

# Καθαρισμός του 'zip_code': Μετατροπή σε ακέραιο (για αφαίρεση του .0) και μετά σε string
df_filtered['zip_code'] = df_filtered['zip_code'].astype(int).astype(str)

print("Προετοιμασία Δεδομένων Ολοκληρώθηκε.")

# ==============================================================================
# TASK 1: Most Popular Items by Zipcode (Το πιο δημοφιλές είδος ανά Τ.Κ.)
# ==============================================================================

# Ομαδοποίηση ανά zip_code και item_description, και άθροιση του όγκου πωληθέντων φιαλών
item_volume_by_zip = df_filtered.groupby(
    ['zip_code', 'item_description']
)['bottles_sold'].sum().reset_index()

# Εύρεση του πιο δημοφιλούς είδους (μεγ. bottles_sold) για κάθε zip_code
idx = item_volume_by_zip.groupby(['zip_code'])['bottles_sold'].transform(max) == item_volume_by_zip['bottles_sold']
most_popular_item_by_zip = item_volume_by_zip[idx]

# Αφαίρεση διπλότυπων (σε περίπτωση ισοπαλίας, κρατάμε το πρώτο)
most_popular_item_by_zip = most_popular_item_by_zip.drop_duplicates(subset=['zip_code'], keep='first')

# Προετοιμασία του πίνακα αποτελεσμάτων
task1_report = most_popular_item_by_zip.sort_values(by='zip_code').rename(columns={
    'item_description': 'most_popular_item',
    'bottles_sold': 'total_bottles_sold_in_zip'
})

print("\nTask 1: Πιο Δημοφιλή Είδη ανά Τ.Κ. (Πρώτα 10):\n", task1_report.head(10).to_markdown(index=False))

# Task 1: Οπτικοποίηση (Top 10 Είδη Συνολικά)
overall_top_items = df_filtered.groupby('item_description')['bottles_sold'].sum().nlargest(10).reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(x='bottles_sold', y='item_description', data=overall_top_items, palette='viridis')
plt.title('Top 10 Most Popular Items (by Bottles Sold, 2016-2019)', fontsize=14)
plt.xlabel('Total Bottles Sold (Συνολικές Πωλήσεις Φιαλών)', fontsize=12)
plt.ylabel('Item Description (Περιγραφή Είδους)', fontsize=12)
plt.tight_layout()
# Αποθήκευση του γραφήματος
plt.savefig('task1_top_10_popular_items_2016_2019.png')
plt.close()
print("Οπτικοποίηση Task 1 αποθηκεύτηκε ως task1_top_10_popular_items_2016_2019.png")

# ==============================================================================
# TASK 2: Sales Percentage Share by Store (Μερίδιο Πωλήσεων ανά Κατάστημα)
# ==============================================================================

# Ομαδοποίηση ανά store_name και άθροιση των εσόδων (sale_dollars)
store_sales = df_filtered.groupby('store_name')['sale_dollars'].sum().reset_index()

# Υπολογισμός των συνολικών πωλήσεων
total_sales = store_sales['sale_dollars'].sum()

# Υπολογισμός του ποσοστιαίου μεριδίου
store_sales['sales_percentage_share'] = (store_sales['sale_dollars'] / total_sales) * 100

# Εύρεση των κορυφαίων 10 καταστημάτων
top_10_stores = store_sales.nlargest(10, 'sales_percentage_share').sort_values(by='sales_percentage_share', ascending=False)
other_sales_share = store_sales['sales_percentage_share'].sum() - top_10_stores['sales_percentage_share'].sum()

# Προετοιμασία του πίνακα αποτελεσμάτων
task2_report = top_10_stores.copy()
task2_report['sales_percentage_share'] = task2_report['sales_percentage_share'].round(2)

print("\nTask 2: Top 10 Καταστήματα με βάση το Μερίδιο Πωλήσεων:\n", task2_report.to_markdown(index=False))

# Task 2: Οπτικοποίηση (Κυκλικό Διάγραμμα)
other_stores_row = pd.DataFrame({
    'store_name': ['Other Stores (Λοιπά Καταστήματα)'],
    'sale_dollars': [store_sales['sale_dollars'].sum() - top_10_stores['sale_dollars'].sum()],
    'sales_percentage_share': [other_sales_share]
})

pie_data = pd.concat([top_10_stores, other_stores_row], ignore_index=True)

plt.figure(figsize=(10, 8))
plt.pie(
    pie_data['sales_percentage_share'],
    labels=pie_data['store_name'],
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=0.85,
    wedgeprops={'edgecolor': 'black'}
)
plt.title('Sales Percentage Share (Top 10 Stores vs. Rest, 2016-2019)', fontsize=14)
plt.tight_layout()
# Αποθήκευση του γραφήματος
plt.savefig('task2_sales_percentage_share_pie.png')
plt.close()
print("Οπτικοποίηση Task 2 αποθηκεύτηκε ως task2_sales_percentage_share_pie.png")