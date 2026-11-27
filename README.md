# Potato Disease Classification using CNN

A deep learning project that uses a Convolutional Neural Network (CNN) to classify potato leaf images and identify potential plant diseases.

The project includes a trained Keras model, a Jupyter notebook for model development, an API, a frontend application, and Google Cloud deployment-related files.

## Project Overview

Plant diseases can significantly affect agricultural productivity. Early identification of plant diseases can help farmers take appropriate measures and reduce crop losses.

This project explores the use of deep learning and computer vision to classify potato leaf images based on their visual characteristics.

A CNN is used to learn image features and classify leaf images into the disease categories defined during model training.

## Tech Stack

- **Python** – Model development and backend
- **TensorFlow / Keras** – CNN model training and inference
- **Jupyter Notebook** – Model experimentation and development
- **React** – Frontend application
- **Google Cloud Platform (GCP)** – Deployment-related components

## Project Structure

```text
Potato-Disease-Classification/
│
├── api/
│   ├── main.py
│   └── requirement.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── README.md
│
├── gcp/
│   ├── main.py
│   └── requirements.txt
│
├── saved_models/
│   └── 1.keras
│
├── notebook.ipynb
├── .gitignore
└── README.md
```

## Model

The project uses a Convolutional Neural Network (CNN) for image classification.

CNNs are commonly used in computer vision because they can learn spatial features from images, such as edges, textures, shapes, and patterns.

The model is saved in Keras format:

```text
saved_models/1.keras
```

The Jupyter notebook contains the model development and experimentation workflow.

## Dataset

The project uses the PlantVillage dataset for plant disease image classification.

The dataset contains images of plant leaves that can be used to train image classification models.

The dataset is not included in this repository because of its size.

You can obtain the dataset from:

- [PlantVillage Dataset on Kaggle](https://www.kaggle.com/datasets/emmarex/plantdisease)

After downloading the dataset, place the required images in the appropriate directory according to the notebook's data-loading configuration.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sparshkhare1306/Potato-Disease-Classification.git
```

Navigate to the project directory:

```bash
cd Potato-Disease-Classification
```

### 2. Set up the Python environment

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install backend dependencies

```bash
pip install -r api/requirement.txt
```

If you are working with the GCP deployment components, install their dependencies separately:

```bash
pip install -r gcp/requirements.txt
```

### 4. Install frontend dependencies

Navigate to the frontend directory:

```bash
cd frontend
```

Install the required packages:

```bash
npm install
```

## Running the Project

### Frontend

From the `frontend` directory, start the React development server:

```bash
npm start
```

The application will typically be available at:

```text
http://localhost:3000
```

### Backend API

From the project root, run:

```bash
python api/main.py
```

The API startup command and endpoint configuration depend on the implementation in `api/main.py`.

## Google Cloud Deployment

The `gcp/` directory contains the project's Google Cloud deployment-related code and dependencies.

Review the configuration in this directory before deploying the application to Google Cloud.

Make sure any required credentials, environment variables, and cloud resources are configured securely.

## Future Improvements

- Improve model accuracy and generalization
- Evaluate performance on unseen potato leaf images
- Add model evaluation metrics and a confusion matrix
- Improve the frontend user experience
- Add additional plant disease classification categories
- Deploy the application to a cloud environment

## Disclaimer

This project is intended for educational and research purposes. Model predictions should not be considered a substitute for professional agricultural diagnosis.

## Author

**Sparsh Khare**

GitHub: [Sparshkhare1306](https://github.com/Sparshkhare1306)
