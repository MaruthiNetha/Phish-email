import pandas as pd
import os

# Define the folder where your files are
folder_path = r'C:\MyWorks\Ai email project'

all_dfs = []

# List of your files and their specific text columns
# We combine 'subject' + 'body' for most, but use 'text_combined' for the big one
files_config = {
    'CEAS_08.csv': ['subject', 'body'],
    'Enron.csv': ['subject', 'body'],
    'Ling.csv': ['subject', 'body'],
    'Nazario.csv': ['subject', 'body'],
    'Nigerian_Fraud.csv': ['subject', 'body'],
    'SpamAssasin.csv': ['subject', 'body'],
    'phishing_email.csv': ['text_combined'] 
}

for file_name, text_cols in files_config.items():
    file_path = os.path.join(folder_path, file_name)
    print(f"Processing: {file_name}...")
    
    df = pd.read_csv(file_path)
    
    # 1. Handle text: If there are two columns (subject/body), join them. 
    if len(text_cols) > 1:
        # Fill empty spots with a space so the code doesn't crash
        df['text'] = df[text_cols[0]].fillna('') + " " + df[text_cols[1]].fillna('')
    else:
        df['text'] = df[text_cols[0]].fillna('')
    
    # 2. Keep only the new 'text' and the original 'label'
    df = df[['text', 'label']]
    all_dfs.append(df)

# Smash everything into one master table
master_df = pd.concat(all_dfs, ignore_index=True)

# Drop any rows that are completely empty
master_df.dropna(subset=['text', 'label'], inplace=True)

# Save the master copy
master_df.to_csv(os.path.join(folder_path, 'master_dataset.csv'), index=False)
print(f"Success! Combined {len(master_df)} emails into master_dataset.csv")