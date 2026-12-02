
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split


def load_csv(path):
    df = pd.read_csv(path)

    return df


def validate_dataframe(df):
    
    # Check label column
    if "label" not in df.columns:
        raise ValueError("Dataset must contain a label column.")

    # Identify pixel columns
    pixel_columns = [
        col for col in df.columns if str(col).startswith("pixel")
    ]

    # Check pixel columns
    if len(pixel_columns) != 784:
        raise ValueError("Dataset must contain exactly 784 pixel columns.")

    # Calculate validation report
    report = {
        "row_count": len(df),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "min_pixel_value": int(df[pixel_columns].min().min()),
        "max_pixel_value": int(df[pixel_columns].max().max()),
        "labels_present": sorted(df["label"].dropna().unique().tolist())
    }

    return report

def clean_dataframe(df):
    # Create a copy to preserve the original dataset
    cleaned_df = df.copy()

    # Remove rows containing missing values
    cleaned_df = cleaned_df.dropna()

    # Remove duplicate rows
    cleaned_df = cleaned_df.drop_duplicates()

    # Keep only valid labels (0 to 24, excluding 9)
    valid_labels = [label for label in range(25) if label != 9]
    cleaned_df = cleaned_df[cleaned_df["label"].isin(valid_labels)]

    # Reset DataFrame index
    cleaned_df = cleaned_df.reset_index(drop=True)

    return cleaned_df

def remap_labels(labels):
    
    unique_labels = sorted(np.unique(labels))

    label_mapping = {
        original_label: new_label
        for new_label, original_label in enumerate(unique_labels)
    }

    remapped_labels = np.array([
        label_mapping[label] for label in labels
    ])

    return remapped_labels, label_mapping  

def normalize_pixels(x):

    x = np.array(x, dtype=np.float32)

    return x / 255.0      

def to_images(x):
    """
    Convert flattened pixel arrays into 28x28 grayscale images.

    Parameters:
        x: Flattened pixel data with 784 features.

    Returns:
        Image array with shape (n, 28, 28, 1).
    """

    x = np.array(x, dtype=np.float32)

    return x.reshape(-1, 28, 28, 1)    

def make_train_val_split(X, y, val_size=0.2, seed=42):
   
    X_train, X_val, y_train, y_val = train_test_split(
        X,
        y,
        test_size=val_size,
        random_state=seed,
        stratify=y
    )

    return X_train, X_val, y_train, y_val    