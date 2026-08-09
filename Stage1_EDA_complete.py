import pandas as pd

# Load the raw dataset
RAW_PATH = 'customer_linelevel_anon.csv'
CLEANED_PATH = 'customer_linelevel_anon_cleaned.csv'

print('Loading dataset...')
df = pd.read_csv(RAW_PATH, encoding='latin-1')
print('Loaded rows:', len(df))
print('Columns:', len(df.columns))
print('')

# Basic overview
print('Data types:')
print(df.dtypes)
print('')
print('Null counts by column:')
print(df.isnull().sum())
print('')
print('Unique count by column:')
print(df.nunique())
print('')

# Convert date columns
DATE_COLS = [
    'subscription_activated_date',
    'current_billing_period_start',
    'current_billing_period_end',
    'subscription_cancellation_date'
]
for col in DATE_COLS:
    df[col] = pd.to_datetime(df[col], errors='coerce')

print('Date column null counts after conversion:')
print(df[DATE_COLS].isnull().sum())
print('')

# Normalize status values and handle missing status
status_map = {
    'cancelled': 'cancelled',
    'canceled': 'cancelled',
    'active': 'active',
    'paused': 'paused',
    'non_renewing': 'non_renewing',
    'non renewing': 'non_renewing',
    'nonrenewing': 'non_renewing',
    'renewal': 'renewal'
}

df['status_clean'] = df['status'].astype(str).str.strip().str.lower()
df['status_clean'] = df['status_clean'].replace(status_map)
df.loc[df['status'].isna(), 'status_clean'] = 'missing'
df.loc[df['status_clean'].isin(['', 'nan', 'none', 'n/a']), 'status_clean'] = 'missing'

print('Status value counts after normalization:')
print(df['status_clean'].value_counts(dropna=False))
print('')

# Flag missing revenue and cancellation state
df['missing_mrr'] = df['MRR_GBP'].isnull()
df['cancelled_and_missing_mrr'] = (df['status_clean'] == 'cancelled') & df['missing_mrr']

print('Missing MRR count:', df['missing_mrr'].sum())
print('Cancelled and missing MRR count:', df['cancelled_and_missing_mrr'].sum())
print('')

# Segment type for downstream analysis

df['segment_type'] = 'has_revenue'
df.loc[df['missing_mrr'], 'segment_type'] = 'missing_revenue'
df.loc[df['cancelled_and_missing_mrr'], 'segment_type'] = 'cancelled_no_revenue'

print('Segment type distribution:')
print(df['segment_type'].value_counts(dropna=False))
print('')

# Flag rows with missing critical fields
critical_cols = ['status_clean', 'subscription_id', 'subscription_activated_date']
df['critical_missing'] = df[critical_cols].isnull().any(axis=1)
print('Rows with missing critical fields:', df['critical_missing'].sum())
print('Sample rows with missing critical fields:')
print(df.loc[df['critical_missing'], critical_cols + ['status', 'MRR_GBP']].head(10))
print('')

# Duplicate and line-item analysis
print('Exact duplicate rows:', df.duplicated().sum())
print('Duplicate subscription IDs count:', df['subscription_id'].duplicated().sum())

grouped = df.groupby('subscription_id').size()
print('Line-item distribution per subscription:')
print(grouped.describe())
print('1 item subscriptions:', (grouped == 1).sum())
print('2 item subscriptions:', (grouped == 2).sum())
print('3+ item subscriptions:', (grouped >= 3).sum())
print('Max line items for one subscription:', grouped.max())
print('')

# Date consistency checks

print('Date consistency checks:')
print('Activation after start count:', ((df['subscription_activated_date'] > df['current_billing_period_start']) & df['current_billing_period_start'].notna()).sum())
print('Start after end count:', ((df['current_billing_period_start'] > df['current_billing_period_end']) & df['current_billing_period_end'].notna()).sum())
print('Cancellation before activation count:', ((df['subscription_cancellation_date'] < df['subscription_activated_date']) & df['subscription_cancellation_date'].notna()).sum())
print('')

# Category review for key columns
for col in ['currency_code', 'item_type', 'item_price_name', 'product_family_group', 'billing_address_country', 'customer_type']:
    if col in df.columns:
        print(f'Value counts for {col}:')
        print(df[col].fillna('missing').value_counts(dropna=False).head(20))
        print('')

# Convert numeric columns safely for sanity checks
for col in ['quantity', 'billing_period_months', 'MRR_GBP', 'MRR_LCUR']:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Numeric sanity checks
print('Numeric sanity checks:')
for col in ['quantity', 'billing_period_months', 'MRR_GBP', 'MRR_LCUR']:
    if col in df.columns:
        print(col)
        print('  Negative values:', (df[col] < 0).sum())
        print('  Zero values:', (df[col] == 0).sum())
        print('  Missing values:', df[col].isnull().sum())
print('')

# Save cleaned dataset for future analysis
cleaned_cols = df.columns
print('Saving cleaned dataset to', CLEANED_PATH)
df.to_csv(CLEANED_PATH, index=False)
print('Saved cleaned dataset.')
