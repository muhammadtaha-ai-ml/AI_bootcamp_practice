# Reading Hands — Deep Learning on Sign Language MNIST

## 1. Project Overview

Reading Hands is a Deep Learning project that focuses on recognizing American Sign Language (ASL) hand gestures using image classification techniques.

The project uses the Sign Language MNIST dataset to classify hand gesture images into 24 different classes, representing letters A–Y, excluding J.

The main objective is to explore data preprocessing, exploratory data analysis, unsupervised learning, neural networks, image classification, and model evaluation.

## 2. Dataset

**Dataset:** Sign Language MNIST  
**Source:** [Kaggle — Sign Language MNIST](https://www.kaggle.com/datasets/datamunge/sign-language-mnist)

The dataset contains grayscale images of hand gestures.

| Dataset | Number of Samples |
|---|---:|
| Training dataset | 27,455 |
| Testing dataset | 7,172 |
| Image dimensions | 28 × 28 |
| Pixel features | 784 |
| Number of classes | 24 |

Each CSV file contains:
- `label`: The actual class of the hand gesture.
- `pixel1` to `pixel784`: Pixel intensity values ranging from 0 to 255.

**Note:** The dataset excludes the letters J and Z because they require motion-based gestures.

## 3. Project Structure

```text
asl_project/
│
├── data/
│   ├── sign_mnist_train.csv
│   └── sign_mnist_test.csv
│
├── src/
│   ├── __init__.py
│   ├── data_utils.py
│   └── models.py
│
├── tests/
│   ├── test_data_utils.py
│   └── test_models.py
│
├── pytest.ini
├── requirements.txt
├── notebook.ipynb
└── README.md
```

## 4. Technologies and Libraries

The following technologies and libraries were used:

- Python
- Jupyter Notebook
- TensorFlow
- Keras
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Pytest

## 5. Project Workflow

### Part 1: Data Loading and ETL

The dataset was loaded from CSV files and processed using custom utility functions.

Main tasks:
- Loading training and testing datasets.
- Validating dataset structure.
- Checking missing values and duplicate records.
- Cleaning invalid records.
- Remapping labels into contiguous class indices.
- Normalizing pixel values from 0–255 to 0–1.
- Reshaping images into 28 × 28 × 1 format.
- Splitting training data into training and validation sets.

### Part 2: Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset.

Main tasks:
- Visualizing class distributions.
- Displaying sample images from different classes.
- Visualizing average images for each class.
- Comparing pixel intensity distributions.
- Examining patterns and variations in hand gestures.

### Part 3: Unsupervised Learning

Unsupervised learning techniques were applied to explore hidden patterns in the dataset.

Methods:
- Principal Component Analysis (PCA).
- K-Means clustering.
- Autoencoder-based feature extraction.

PCA was used for dimensionality reduction, while K-Means clustering was evaluated using Adjusted Rand Index (ARI) and Normalized Mutual Information (NMI).

An autoencoder was also developed to learn compressed representations of image data.

### Part 4: MLP Baseline Model

A Multi-Layer Perceptron (MLP) model was developed as the baseline classification model.

Architecture:
- Input layer: 784 features.
- Hidden layer 1: 256 neurons with ReLU activation.
- Hidden layer 2: 128 neurons with ReLU activation.
- Dropout: 0.3.
- Output layer: 24 neurons with Softmax activation.

Early Stopping was used to monitor validation loss and prevent unnecessary training.

### Part 5: Convolutional Neural Network (CNN)

A Convolutional Neural Network was developed for image classification.

Architecture:
- Input layer: 28 × 28 × 1.
- First convolutional layer: 32 filters.
- First MaxPooling layer.
- Second convolutional layer: 64 filters.
- Second MaxPooling layer.
- Flatten layer.
- Dense layer: 128 neurons.
- Dropout: 0.3.
- Output layer: 24 neurons with Softmax activation.

Two CNN experiments were performed:
1. CNN without data augmentation.
2. CNN with data augmentation using random rotation, translation, and zoom.

The models were evaluated using validation accuracy, test accuracy, confusion matrix, and classification report.

### Part 6: Unit Testing

Pytest was used to test the utility functions and deep learning models.

Two test files were created:

- `test_data_utils.py`
- `test_models.py`

A total of 16 unit tests were executed successfully.

### Part 7: Theory Questions

The final section covers theoretical concepts related to:

- Regression.
- Machine Learning.
- Neural Networks.
- Deep Learning.

## 6. Model Performance

The following table presents the actual model evaluation results.

| Model | Parameters | Validation Accuracy | Test Accuracy |
|---|---:|---:|---:|
| MLP | 236,952 | 100.00% | 78.22% |
| CNN Without Augmentation | 423,448 | 100.00% | 93.80% |
| CNN With Augmentation | 423,448 | 99.05% | 97.52% |

**Best Performing Model:** CNN with Data Augmentation.

It achieved the highest test accuracy of **97.52%**.

## 7. Unsupervised Learning Results

K-Means clustering was evaluated using three different feature representations.

| Feature Representation | ARI | NMI |
|---|---:|---:|
| Original Pixel Features | 0.078438 | 0.251268 |
| PCA Features (50) | 0.076267 | 0.243498 |
| Autoencoder Latent Features (32) | 0.108148 | 0.325193 |

The autoencoder latent representation achieved the highest ARI and NMI scores among the three approaches.

## 8. Model Evaluation

The best CNN model was evaluated using:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.
- Classification report.
- Five most common classification mistakes.

The CNN with data augmentation achieved:

- **Test Accuracy:** 97.52%
- **Weighted Precision:** 97.67%
- **Weighted Recall:** 97.52%
- **Weighted F1-score:** 97.49%

## 9. Unit Testing Results

All unit tests passed successfully.

Command used:

```bash
python -m pytest -q
```

Result:

```text
16 passed in 12.57s
```

## 10. How to Run the Project

### Step 1: Clone or Download the Project

Download the project files and open the project directory.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Place the Dataset

Download the Sign Language MNIST dataset from Kaggle and place both CSV files inside the `data/` directory.

### Step 5: Run the Notebook

Open Jupyter Notebook:

```bash
jupyter notebook
```

Open `notebook.ipynb` and execute the cells from beginning to end.

### Step 6: Run Unit Tests

```bash
python -m pytest -q
```

## 11. Conclusion

This project demonstrates the application of Machine Learning and Deep Learning techniques for American Sign Language hand gesture classification.

Different approaches, including PCA, K-Means clustering, Autoencoders, MLP, and CNN, were implemented and evaluated.

Among the classification models, the CNN with data augmentation achieved the best test accuracy of 97.52%.

The project also demonstrates the importance of data preprocessing, feature extraction, model evaluation, and software testing in developing a reliable machine learning application.

---

**Project:** Reading Hands — Deep Learning on Sign Language MNIST  
**Language:** Python  
**Framework:** TensorFlow / Keras  
**Testing Framework:** Pytest