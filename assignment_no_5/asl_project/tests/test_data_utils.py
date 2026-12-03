import numpy as np
import pandas as pd
import pytest

from src.data_utils import (
    load_csv,
    validate_dataframe,
    clean_dataframe,
    remap_labels,
    normalize_pixels,
    to_images,
    make_train_val_split
)


def create_sample_dataframe():
    data = {
        "label": [0, 1, 2, 0],
    }

    for i in range(1, 785):
        data[f"pixel{i}"] = [100, 150, 200, 50]

    return pd.DataFrame(data)


def test_load_csv(tmp_path):
    df = create_sample_dataframe()
    file_path = tmp_path / "sample.csv"
    df.to_csv(file_path, index=False)

    loaded_df = load_csv(file_path)

    assert len(loaded_df) == 4


def test_validate_dataframe():
    df = create_sample_dataframe()

    report = validate_dataframe(df)

    assert report["row_count"] == 4
    assert report["missing_values"] == 0


def test_validate_dataframe_missing_label():
    df = create_sample_dataframe()
    df = df.drop(columns=["label"])

    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_validate_dataframe_wrong_pixel_count():
    df = create_sample_dataframe()
    df = df.drop(columns=["pixel784"])

    with pytest.raises(ValueError):
        validate_dataframe(df)


def test_clean_dataframe():
    df = create_sample_dataframe()
    cleaned_df = clean_dataframe(df)

    assert cleaned_df.isnull().sum().sum() == 0
    assert cleaned_df.duplicated().sum() == 0


def test_remap_labels():
    labels = np.array([0, 2, 4, 2])

    remapped, mapping = remap_labels(labels)

    assert remapped.tolist() == [0, 1, 2, 1]
    assert mapping == {0: 0, 2: 1, 4: 2}


def test_normalize_pixels():
    pixels = np.array([[0, 127.5, 255]])

    normalized = normalize_pixels(pixels)

    assert normalized.dtype == np.float32
    assert normalized.min() == 0.0
    assert normalized.max() == 1.0


def test_to_images():
    pixels = np.zeros((2, 784))

    images = to_images(pixels)

    assert images.shape == (2, 28, 28, 1)


def test_make_train_val_split():
    X = np.random.rand(100, 784)
    y = np.array([0] * 50 + [1] * 50)

    X_train, X_val, y_train, y_val = make_train_val_split(X, y)

    assert len(X_train) == 80
    assert len(X_val) == 20
    assert len(y_train) == 80
    assert len(y_val) == 20