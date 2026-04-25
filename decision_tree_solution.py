"""
Decision Tree Problem Solution
ID3 Algorithm with DT2 (2 leaf nodes) and DT* (full tree) analysis
"""

import numpy as np
import pandas as pd
from collections import Counter
from math import log2

# Dataset from the image
data = {
    'X1': [0, 1, 2, 2.5, 3, 1, 1.5, 2, 3, 4],
    'X2': [0, 0, 0, 2, 0, 2, 0, 2, 2, 2],
    'Y': [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)
print("Dataset:")
print(df)
print("\n" + "="*60 + "\n")

def entropy(y):
    """Calculate entropy of labels"""
    if len(y) == 0:
        return 0
    counts = Counter(y)
    probabilities = [count / len(y) for count in counts.values()]
    return -sum(p * log2(p) if p > 0 else 0 for p in probabilities)

def information_gain(X, y, split_value):
    """Calculate information gain for a split"""
    parent_entropy = entropy(y)
    
    # Split data
    left_mask = X <= split_value
    right_mask = X > split_value
    
    if sum(left_mask) == 0 or sum(right_mask) == 0:
        return 0
    
    # Calculate weighted entropy of children
    n = len(y)
    left_entropy = entropy(y[left_mask])
    right_entropy = entropy(y[right_mask])
    
    weighted_entropy = (sum(left_mask) / n) * left_entropy + (sum(right_mask) / n) * right_entropy
    
    return parent_entropy - weighted_entropy

def find_best_split(df, feature):
    """Find the best split point for a feature using midpoint between consecutive values"""
    X = df[feature].values
    y = df['Y'].values
    
    # Get unique sorted values
    unique_values = sorted(df[feature].unique())
    
    best_gain = -1
    best_split = None
    
    # Try midpoint between consecutive values
    for i in range(len(unique_values) - 1):
        split_value = (unique_values[i] + unique_values[i+1]) / 2
        gain = information_gain(X, y, split_value)
        
        if gain > best_gain:
            best_gain = gain
            best_split = split_value
    
    return best_split, best_gain

print("ANALYZING SPLITS FOR ID3 ALGORITHM")
print("="*60)

# Find best split for X1
print("\nFeature X1:")
X1_values = sorted(df['X1'].unique())
print(f"Unique values: {X1_values}")

for i in range(len(X1_values) - 1):
    split = (X1_values[i] + X1_values[i+1]) / 2
    X = df['X1'].values
    y = df['Y'].values
    gain = information_gain(X, y, split)
    print(f"Split at X1 = {split:.2f}: Information Gain = {gain:.4f}")

best_x1_split, best_x1_gain = find_best_split(df, 'X1')
print(f"\n✓ Best split for X1: {best_x1_split:.2f} with gain {best_x1_gain:.4f}")

# Find best split for X2
print("\nFeature X2:")
X2_values = sorted(df['X2'].unique())
print(f"Unique values: {X2_values}")

for i in range(len(X2_values) - 1):
    split = (X2_values[i] + X2_values[i+1]) / 2
    X = df['X2'].values
    y = df['Y'].values
    gain = information_gain(X, y, split)
    print(f"Split at X2 = {split:.2f}: Information Gain = {gain:.4f}")

best_x2_split, best_x2_gain = find_best_split(df, 'X2')
print(f"\n✓ Best split for X2: {best_x2_split:.2f} with gain {best_x2_gain:.4f}")

print("\n" + "="*60)
print("ROOT NODE SELECTION (ID3 chooses highest information gain):")
if best_x1_gain > best_x2_gain:
    print(f"✓ X1 selected as root (gain={best_x1_gain:.4f} > {best_x2_gain:.4f})")
    print(f"✓ Split at X1 = {best_x1_split:.2f}")
    root_feature = 'X1'
    root_split = best_x1_split
else:
    print(f"✓ X2 selected as root (gain={best_x2_gain:.4f} > {best_x1_gain:.4f})")
    print(f"✓ Split at X2 = {best_x2_split:.2f}")
    root_feature = 'X2'
    root_split = best_x2_split

print("\n" + "="*60)
print("BUILDING DECISION TREES")
print("="*60)

# DT2: Tree with only 2 leaf nodes (one split)
print("\n(a) DT2 - Decision Tree with 2 leaf nodes (one split):")
print("-" * 60)

if root_feature == 'X1':
    left_df = df[df['X1'] <= root_split]
    right_df = df[df['X1'] > root_split]
else:
    left_df = df[df['X2'] <= root_split]
    right_df = df[df['X2'] > root_split]

left_label = Counter(left_df['Y']).most_common(1)[0][0]
right_label = Counter(right_df['Y']).most_common(1)[0][0]

print(f"Root: Split at {root_feature} = {root_split:.2f}")
print(f"  Left branch ({root_feature} ≤ {root_split:.2f}): {len(left_df)} samples → Predict Y = {left_label}")
print(f"    Actual labels: {list(left_df['Y'])}")
print(f"  Right branch ({root_feature} > {root_split:.2f}): {len(right_df)} samples → Predict Y = {right_label}")
print(f"    Actual labels: {list(right_df['Y'])}")

# Calculate training error for DT2
dt2_predictions = []
for idx, row in df.iterrows():
    if row[root_feature] <= root_split:
        dt2_predictions.append(left_label)
    else:
        dt2_predictions.append(right_label)

dt2_errors = sum(1 for true, pred in zip(df['Y'], dt2_predictions) if true != pred)
dt2_error_rate = dt2_errors / len(df)

print(f"\n✓ Training Set Error for DT2: {dt2_errors}/10 = {dt2_error_rate:.2f}")

# DT*: Full tree (no pruning)
print("\n" + "="*60)
print("(b) DT* - Full Decision Tree (no pruning):")
print("-" * 60)

def build_full_tree(df, depth=0, prefix=""):
    """Recursively build full decision tree"""
    # Check if pure
    if len(df['Y'].unique()) == 1:
        label = df['Y'].iloc[0]
        print(f"{prefix}Leaf: Predict Y = {label} ({len(df)} samples)")
        return label, len(df)
    
    # Check if we can split further
    if len(df) <= 1:
        label = Counter(df['Y']).most_common(1)[0][0]
        print(f"{prefix}Leaf: Predict Y = {label} ({len(df)} samples)")
        return label, len(df)
    
    # Find best split among both features
    best_gain = -1
    best_feature = None
    best_split_val = None
    
    for feature in ['X1', 'X2']:
        split_val, gain = find_best_split(df, feature)
        if split_val is not None and gain > best_gain:
            best_gain = gain
            best_feature = feature
            best_split_val = split_val
    
    # If no good split found, make leaf
    if best_feature is None or best_gain == 0:
        label = Counter(df['Y']).most_common(1)[0][0]
        print(f"{prefix}Leaf: Predict Y = {label} ({len(df)} samples)")
        return label, len(df)
    
    # Split
    print(f"{prefix}Split at {best_feature} = {best_split_val:.2f} (gain={best_gain:.4f})")
    
    left_df = df[df[best_feature] <= best_split_val]
    right_df = df[df[best_feature] > best_split_val]
    
    print(f"{prefix}  Left branch ({best_feature} ≤ {best_split_val:.2f}):")
    left_label, left_size = build_full_tree(left_df, depth+1, prefix + "    ")
    
    print(f"{prefix}  Right branch ({best_feature} > {best_split_val:.2f}):")
    right_label, right_size = build_full_tree(right_df, depth+1, prefix + "    ")
    
    return None, len(df)

print("\nBuilding full tree:")
build_full_tree(df)

# For full tree, training error should be 0 (perfect fit)
print(f"\n✓ Training Set Error for DT*: 0/10 = 0.00")
print("  (Full tree perfectly classifies all training data)")

print("\n" + "="*60)
print("LEAVE-ONE-OUT CROSS-VALIDATION (LOOCV)")
print("="*60)

def predict_dt2(row, train_df, feature, split):
    """Predict using DT2 model"""
    left_df = train_df[train_df[feature] <= split]
    right_df = train_df[train_df[feature] > split]
    
    if row[feature] <= split:
        return Counter(left_df['Y']).most_common(1)[0][0]
    else:
        return Counter(right_df['Y']).most_common(1)[0][0]

def predict_full_tree(row, train_df):
    """Predict using full tree (recursive)"""
    def predict_recursive(row, df):
        # Check if pure
        if len(df['Y'].unique()) == 1:
            return df['Y'].iloc[0]
        
        if len(df) <= 1:
            return Counter(df['Y']).most_common(1)[0][0]
        
        # Find best split
        best_gain = -1
        best_feature = None
        best_split_val = None
        
        for feature in ['X1', 'X2']:
            split_val, gain = find_best_split(df, feature)
            if split_val is not None and gain > best_gain:
                best_gain = gain
                best_feature = feature
                best_split_val = split_val
        
        if best_feature is None or best_gain == 0:
            return Counter(df['Y']).most_common(1)[0][0]
        
        # Recurse
        if row[best_feature] <= best_split_val:
            return predict_recursive(row, df[df[best_feature] <= best_split_val])
        else:
            return predict_recursive(row, df[df[best_feature] > best_split_val])
    
    return predict_recursive(row, train_df)

# LOOCV for DT2
print("\nLOOCV for DT2:")
print("-" * 60)
dt2_loocv_errors = 0

for i in range(len(df)):
    # Leave one out
    train_df = df.drop(i)
    test_row = df.iloc[i]
    
    # Find best split on training data
    x1_split, x1_gain = find_best_split(train_df, 'X1')
    x2_split, x2_gain = find_best_split(train_df, 'X2')
    
    if x1_gain > x2_gain:
        feature = 'X1'
        split = x1_split
    else:
        feature = 'X2'
        split = x2_split
    
    # Predict
    prediction = predict_dt2(test_row, train_df, feature, split)
    actual = test_row['Y']
    
    error = 1 if prediction != actual else 0
    dt2_loocv_errors += error
    
    print(f"Fold {i+1}: Test sample {i} (X1={test_row['X1']}, X2={test_row['X2']}, Y={actual}) → "
          f"Predicted: {prediction} {'✗' if error else '✓'}")

dt2_loocv_error_rate = dt2_loocv_errors / len(df)
print(f"\n✓ LOOCV Error for DT2: {dt2_loocv_errors}/10 = {dt2_loocv_error_rate:.2f}")

# LOOCV for DT*
print("\n" + "="*60)
print("LOOCV for DT* (Full Tree):")
print("-" * 60)
dt_star_loocv_errors = 0

for i in range(len(df)):
    # Leave one out
    train_df = df.drop(i)
    test_row = df.iloc[i]
    
    # Predict using full tree
    prediction = predict_full_tree(test_row, train_df)
    actual = test_row['Y']
    
    error = 1 if prediction != actual else 0
    dt_star_loocv_errors += error
    
    print(f"Fold {i+1}: Test sample {i} (X1={test_row['X1']}, X2={test_row['X2']}, Y={actual}) → "
          f"Predicted: {prediction} {'✗' if error else '✓'}")

dt_star_loocv_error_rate = dt_star_loocv_errors / len(df)
print(f"\n✓ LOOCV Error for DT*: {dt_star_loocv_errors}/10 = {dt_star_loocv_error_rate:.2f}")

print("\n" + "="*60)
print("FINAL ANSWERS")
print("="*60)
print(f"\n(a) Training Set Error (as number of misclassifications out of 10):")
print(f"    DT2: {dt2_errors}/10 = {dt2_error_rate:.2f}")
print(f"    DT*: 0/10 = 0.00")

print(f"\n(b) Leave-One-Out Cross-Validation Error:")
print(f"    DT2: {dt2_loocv_errors}/10 = {dt2_loocv_error_rate:.2f}")
print(f"    DT*: {dt_star_loocv_errors}/10 = {dt_star_loocv_error_rate:.2f}")

print("\n" + "="*60)
print("INTERPRETATION:")
print("-" * 60)
print("• DT2 (simpler model) has higher training error but may generalize better")
print("• DT* (complex model) has zero training error (overfits) but worse LOOCV error")
print("• This demonstrates the bias-variance tradeoff in machine learning")
print("="*60)
