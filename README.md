# PyTorch Learning App - Project Structure

## 📁 Directory Structure

```
pytorch-learning-app/
│
├── app.py                          # Main Streamlit application entry point
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── PROJECT_STRUCTURE.md           # This file
│
├── pages/                          # Streamlit pages (multi-page app)
│   ├── 1_🎯_Tensor_Basics.py
│   ├── 2_🔧_Tensor_Operations.py
│   ├── 3_⚡_Autograd.py
│   ├── 4_📊_Activation_Functions.py
│   ├── 5_📉_Gradient_Descent.py
│   ├── 6_🧠_Neural_Networks.py
│   ├── 7_🔍_Optimizers.py
│   ├── 8_🎨_CNNs.py
│   ├── 9_🔄_RNNs.py
│   └── 10_👁️_Attention.py
│
├── utils/                          # Utility modules
│   ├── __init__.py
│   ├── components.py              # Reusable UI components
│   ├── animations.py              # Animation helper functions
│   ├── pytorch_helpers.py         # PyTorch-specific utilities
│   └── styling.py                 # CSS and styling utilities
│
├── assets/                         # Static assets
│   ├── images/                    # Image files
│   ├── styles/                    # Additional CSS files
│   │   └── custom.css
│   └── data/                      # Sample datasets
│
├── models/                         # Pre-built PyTorch models
│   ├── __init__.py
│   ├── simple_nn.py               # Simple neural network examples
│   ├── cnn_models.py              # CNN architectures
│   └── rnn_models.py              # RNN architectures
│
└── config/                         # Configuration files
    ├── __init__.py
    └── settings.py                # App settings and constants
```

## 📝 File Descriptions

### Core Files

- **app.py**: Main entry point for the Streamlit application. Contains the home page and navigation logic.
- **requirements.txt**: Lists all Python package dependencies needed to run the app.

### Pages Directory (`pages/`)

Each file in this directory becomes a separate page in the Streamlit app:

- Naming convention: `N_EMOJI_PageName.py` (N is the order number)
- Each page is self-contained and focuses on one concept
- Pages are automatically discovered by Streamlit

### Utils Directory (`utils/`)

Reusable code modules:

- **components.py**: UI components like cards, code blocks, sliders, explanation boxes