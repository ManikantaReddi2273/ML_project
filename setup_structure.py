import os

# Base directory: current folder where the script is run
base_dir = os.getcwd()

# Folder structure
folders = [
    "data/raw",
    "data/processed",
    "data/external",
    "notebooks",
    "src",
    "models",
    "outputs"
]

# Files to create with optional starter content
files = {
    "src/__init__.py": "",
    "src/data_preprocessing.py": "# Data cleaning & feature engineering\n",
    "src/model_training.py": "# Model training logic\n",
    "src/model_evaluation.py": "# Model evaluation metrics\n",
    "src/utils.py": "# Helper functions\n",
    "requirements.txt": "",
    "README.md": "# Machine Learning Project\n",
    "main.py": "# Entry point for running the project\n"
}

# Create folders
for folder in folders:
    path = os.path.join(base_dir, folder)
    os.makedirs(path, exist_ok=True)

# Create files
for filepath, content in files.items():
    path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("\n✅ Machine Learning project structure created successfully in:")
print(base_dir)
