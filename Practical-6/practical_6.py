import pandas as pd
from sklearn.model_selection import train_test_split

def split_dataset(input_file):
    print("--- PRACTICAL 6: Dataset Splitting (Train/Test Split) ---\n")
    
    # 1. Load the feature-engineered dataset from Practical 5
    print(f"Loading dataset from '{input_file}'...")
    df = pd.read_csv(input_file, low_memory=False)
    print(f"Total Rows Loaded: {len(df):,}")
    
    # 2. Select Features (X) and Target Label (y)
    feature_columns = [
        'ip_request_count', 
        'time_diff_seconds', 
        'status_code_404_count', 
        'is_bot_agent', 
        'url_entropy'
    ]
    
    X = df[feature_columns]
    y = df['label']
    
    print("\n--- Selected Feature Columns (X) ---")
    print(list(X.columns))
    
    # 3. Perform Stratified Train-Test Split (80% Train, 20% Test)
    print("\nSplitting dataset into 80% Training set and 20% Testing set...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=0.20, 
        random_state=42, 
        stratify=y
    )
    
    # 4. Handle Imbalanced Dataset (PDF Requirement)
    try:
        from imblearn.over_sampling import SMOTE
        print("\n[Balancing] 'imblearn' found! Applying SMOTE (Oversampling) to balance the training set...")
        smote = SMOTE(random_state=42)
        X_train_bal, y_train_bal = smote.fit_resample(X_train, y_train)
    except ImportError:
        print("\n⚠️ 'imblearn' not installed. Falling back to Random Undersampling of majority class...")
        train_df = X_train.copy()
        train_df['label'] = y_train
        
        # Find minimum class size
        min_class_size = train_df['label'].value_counts().min()
        
        # Undersample all classes to match the smallest class
        balanced_dfs = []
        for label in train_df['label'].unique():
            class_df = train_df[train_df['label'] == label]
            balanced_dfs.append(class_df.sample(n=min_class_size, random_state=42))
            
        balanced_train_df = pd.concat(balanced_dfs).sample(frac=1, random_state=42).reset_index(drop=True)
        X_train_bal = balanced_train_df.drop(columns=['label'])
        y_train_bal = balanced_train_df['label']
        
    print("\n--- Balanced Training Set Label Distribution ---")
    bal_dist = y_train_bal.value_counts(normalize=True) * 100
    for label, pct in bal_dist.items():
        print(f"  • {label.upper():<15}: {y_train_bal.value_counts()[label]:,} ({pct:.2f}%)")

    # 5. Save Training and Testing Sets to CSV
    X_train_full = X_train_bal.copy()
    X_train_full['label'] = y_train_bal
    
    X_test_full = X_test.copy()
    X_test_full['label'] = y_test
    
    X_train_full.to_csv("train_dataset.csv", index=False)
    X_test_full.to_csv("test_dataset.csv", index=False)
    
    print("\n💾 Saved balanced 'train_dataset.csv' and 'test_dataset.csv' successfully!")

if __name__ == "__main__":
    split_dataset("../Practical-5/engineered_features.csv")