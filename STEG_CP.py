import pandas as pd
 1/ Load the dataset
 df = pd.read_csv("STEG_BILLING_HISTORY.csv")
# # Display the first 10 rows and store them in client_0_bills
client_0_bills = df.head(10)
print(client_0_bills)

 2/ Data type of (client_0_bills)
print(type(client_0_bills))

 3/ Display dataset information
print("=== General Dataset Information ===")
df.info()

# Number of rows and columns
rows, cols = df.shape
print(f"Number of rows: {rows}")
print(f"Number of columns: {columns}")

# Number of categorical features
categorical_features = df.select_dtypes(include=['object']).columns
print(f"Number of categorical features: {len(categorical_features)}")
print("Categorical columns:", list(categorical_features))

# Memory usage
memory_usage = df.memory_usage(deep=True).sum()
print(f"Memory usage: {memory_usage / (1024*1024):.2f} MB")

 4/ Inspect missing values
missing_values = df.isnull().sum()
print("=== Missing Values ===")

 5/ Stratégie pour traiter les valeurs manquantes :
for column in df.columns:
    if df[column].isnull().sum() > 0:
        if df[column].dtype in ['float64', 'int64']:
            df[column].fillna(df[column].median(), inplace=True)
        else:
            df[column].fillna(df[column].mode()[0], inplace=True)

print(" Missing values handled successfully")
print(df.isnull().sum())

 6/ Descriptive Statistics(numerical)
numeric_stats = df.describe()
print(numeric_stats)

 7. Sélection des enregistrements de factures pour le client avec un id = 'train_Client_0'
## Method 1 → Using boolean indexing.
client_0_bills_method1 = df[df['client_id'] == 'train_Client_0']
print(client_0_bills_method1)
## Method 2 → Using query().
client_0_bills_method2 = df.query("client_id == 'train_Client_0'")
print(client_0_bills_method2)

 8/ Encoding counter_type
from sklearn.preprocessing import LabelEncoder
encoder = LabelEncoder()
df['counter_type'] = encoder.fit_transform(df['counter_type'])

 9/ Dropping counter_statue
df.drop(columns=['counter_statue'], inplace=True)

