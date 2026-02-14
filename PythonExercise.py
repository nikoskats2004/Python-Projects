import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =============================================================================
# 1. ΦΟΡΤΩΣΗ ΚΑΙ ΠΡΟΕΤΟΙΜΑΣΙΑ ΔΕΔΟΜΕΝΩΝ
# =============================================================================

# ΠΡΟΣΟΧΗ: Βεβαιωθείτε ότι το αρχείο csv είναι στον ίδιο φάκελο με αυτό το script.
# Αν όχι, αντικαταστήστε το όνομα με την πλήρη διαδρομή (π.χ. r"C:\Users\...\finance_liquor_sales.csv")
file_name = "finance_liquor_sales.csv"

try:
    df = pd.read_csv(file_name)
    print("Το αρχείο φορτώθηκε επιτυχώς.")
except FileNotFoundError:
    print("ΣΦΑΛΜΑ: Το αρχείο δεν βρέθηκε. Ελέγξτε τη διαδρομή ή μετακινήστε το csv στον ίδιο φάκελο.")
    exit()

# Μετατροπή της στήλης ημερομηνίας
df['date'] = pd.to_datetime(df['date'])

# Φιλτράρισμα για τα έτη 2016-2019
mask = (df['date'].dt.year >= 2016) & (df['date'].dt.year <= 2019)
df = df[mask].copy()

# Καθαρισμός γραμμών με κενά (NaN) σε κρίσιμες στήλες
cols_to_check = ['zip_code', 'item_description', 'store_name', 'bottles_sold', 'sale_dollars']
df.dropna(subset=cols_to_check, inplace=True)

# Διόρθωση μορφής Ταχυδρομικού Κώδικα (αφαίρεση δεκαδικών)
df['zip_code'] = df['zip_code'].astype(int).astype(str)

print("Ο καθαρισμός δεδομένων ολοκληρώθηκε.")

# =============================================================================
# TASK 1: Πιο Δημοφιλή Είδη ανά Τ.Κ. (Most Popular Items by Zipcode)
# =============================================================================

print("\n--- TASK 1: ΑΠΟΤΕΛΕΣΜΑΤΑ ---")

# Ομαδοποίηση και εύρεση του κορυφαίου είδους ανά Zip Code
grouped = df.groupby(['zip_code', 'item_description'])['bottles_sold'].sum().reset_index()
# Ταξινόμηση ώστε το είδος με τις περισσότερες πωλήσεις να είναι πρώτο σε κάθε group
top_items = grouped.sort_values(['zip_code', 'bottles_sold'], ascending=[True, False])
# Κρατάμε μόνο την πρώτη εγγραφή (top item) για κάθε Zip Code
top_items_per_zip = top_items.drop_duplicates(subset=['zip_code'], keep='first')

print("Δείγμα αποτελεσμάτων (Top 10 Zip Codes):")
print(top_items_per_zip[['zip_code', 'item_description', 'bottles_sold']].head(10).to_string(index=False))

# --- Οπτικοποίηση Task 1 (Bar Chart) ---
# Βρίσκουμε τα 10 πιο δημοφιλή προϊόντα συνολικά για να φτιάξουμε το γράφημα
overall_top = df.groupby('item_description')['bottles_sold'].sum().nlargest(10).reset_index()

plt.figure(figsize=(10, 6))
# Προσθήκη hue και legend=False για να αποφύγουμε το warning
sns.barplot(
    data=overall_top, 
    x='bottles_sold', 
    y='item_description', 
    hue='item_description', 
    palette='viridis', 
    legend=False
)
plt.title('Top 10 Most Popular Items (2016-2019)')
plt.xlabel('Bottles Sold')
plt.ylabel('Item Description')
plt.tight_layout()
plt.savefig('task1_top_items.png')
print(" Το γράφημα αποθηκεύτηκε ως: task1_top_items.png")

# =============================================================================
# TASK 2: Μερίδιο Πωλήσεων ανά Κατάστημα (Sales Share by Store)
# =============================================================================

print("\n--- TASK 2: ΑΠΟΤΕΛΕΣΜΑΤΑ ---")

# Υπολογισμός συνολικών πωλήσεων ($) ανά κατάστημα
store_sales = df.groupby('store_name')['sale_dollars'].sum().reset_index()
total_revenue = store_sales['sale_dollars'].sum()

# Υπολογισμός ποσοστού επί του συνόλου
store_sales['share'] = (store_sales['sale_dollars'] / total_revenue) * 100

# Διαχωρισμός: Top 10 καταστήματα και "Όλα τα άλλα"
top_stores = store_sales.nlargest(10, 'share').sort_values('share', ascending=False)
others_share = 100 - top_stores['share'].sum()

print("Top 10 Καταστήματα με βάση το τζίρο (%):")
print(top_stores[['store_name', 'share']].round(2).to_string(index=False))

# --- Οπτικοποίηση Task 2 (Pie Chart) ---
# Δημιουργία δεδομένων για την πίτα (Top 10 + Other)
others_row = pd.DataFrame({'store_name': ['Other Stores'], 'share': [others_share]})
pie_data = pd.concat([top_stores[['store_name', 'share']], others_row], ignore_index=True)

plt.figure(figsize=(9, 9))
plt.pie(
    pie_data['share'], 
    labels=pie_data['store_name'], 
    autopct='%1.1f%%', 
    startangle=140,
    wedgeprops={'edgecolor': 'white'}
)
plt.title('Sales Percentage Share by Store (Top 10 vs Others)')
plt.tight_layout()
plt.savefig('task2_store_share.png')
print(" Το γράφημα αποθηκεύτηκε ως: task2_store_share.png")

print("\n Η διαδικασία ολοκληρώθηκε επιτυχώς!")