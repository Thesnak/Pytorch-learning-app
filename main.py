import os

# Define the folder structure
structure = {
    "pytorch-learning-app": {
        "pages": [
            "1_🎯_Tensor_Basics.py",
            "2_🔧_Tensor_Operations.py",
            "3_⚡_Autograd.py",
            "4_📊_Activation_Functions.py",
            "5_📉_Gradient_Descent.py",
            "6_🧠_Neural_Networks.py",
            "7_🔍_Optimizers.py",
            "8_🎨_CNNs.py",
            "9_🔄_RNNs.py",
            "10_👁️_Attention.py"
        ],
        "utils": [
            "__init__.py",
            "components.py",
            "animations.py",
            "pytorch_helpers.py",
            "styling.py"
        ],
        "assets": {
            "images": [],
            "styles": ["custom.css"],
            "data": []
        },
        "models": [
            "__init__.py",
            "simple_nn.py",
            "cnn_models.py",
            "rnn_models.py"
        ],
        "config": [
            "__init__.py",
            "settings.py"
        ],
        # Root-level files
        "_files": [
            "app.py",
            "requirements.txt",
            "README.md",
            "PROJECT_STRUCTURE.md"
        ]
    }
}


def create_structure(base_path, structure_dict):
    """Recursively create folder structure and files"""
    for name, content in structure_dict.items():
        base_dir = os.path.join(base_path, name)
        os.makedirs(base_dir, exist_ok=True)
        print(f"📁 Created directory: {base_dir}")

        for item in content:
            if isinstance(content, dict):  # Nested directories like assets/
                create_structure(base_dir, content)
                break

            if item == "_files":  # Skip special marker
                continue

            # If content is list of files (like pages/, utils/, etc.)
            if isinstance(content, list):
                for f in content:
                    file_path = os.path.join(base_dir, f)
                    with open(file_path, "w", encoding="utf-8") as file:
                        file.write("")  # Create empty file
                    print(f"📄 Created file: {file_path}")

            # Handle root-level files (special marker)
            if "_files" in content:
                for f in content["_files"]:
                    file_path = os.path.join(base_dir, f)
                    with open(file_path, "w", encoding="utf-8") as file:
                        file.write("")
                    print(f"📄 Created file: {file_path}")


# Run the script
if __name__ == "__main__":
    root = os.getcwd()  # Create in current working directory
    create_structure(root, structure)
    print("\n✅ Project structure created successfully!")
