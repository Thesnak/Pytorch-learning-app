"""
PyTorch Concepts Learning App - Main Entry Point
A Streamlit app for learning PyTorch concepts through interactive animations
"""

import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="PyTorch Learning Hub",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    css = """
    <style>
    /* Main app styling */
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .concept-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .code-block {
        background: #282c34;
        color: #abb2bf;
        padding: 1rem;
        border-radius: 8px;
        font-family: 'Courier New', monospace;
        margin: 1rem 0;
    }
    
    .animation-container {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 1.5rem 0;
    }
    
    .level-badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    
    .beginner { background: #d4edda; color: #155724; }
    .intermediate { background: #fff3cd; color: #856404; }
    .advanced { background: #f8d7da; color: #721c24; }
    
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

load_css()

# Main header
st.markdown("""
<div class="main-header">
    <h1>🔥 PyTorch Learning Hub</h1>
    <p>Master PyTorch concepts through interactive animations and visualizations</p>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("📚 Navigation")
st.sidebar.markdown("---")

# Category selection
category = st.sidebar.radio(
    "Choose a Category:",
    ["🏠 Home", "🎯 Fundamentals", "🧠 Neural Networks", "🚀 Advanced Topics", "💡 Examples"]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip**: Start with Fundamentals if you're new to PyTorch!")

# Main content based on selection
if category == "🏠 Home":
    st.markdown("""
    ## Welcome to PyTorch Learning Hub! 👋
    
    This interactive application helps you understand PyTorch concepts through **visual animations** 
    and **hands-on experimentation**.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="concept-card">
            <h3>🎯 Fundamentals</h3>
            <span class="level-badge beginner">Beginner</span>
            <p style="margin-top: 1rem;">Learn tensor basics, operations, and autograd with interactive visualizations.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="concept-card">
            <h3>🧠 Neural Networks</h3>
            <span class="level-badge intermediate">Intermediate</span>
            <p style="margin-top: 1rem;">Explore activation functions, loss landscapes, and training dynamics.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="concept-card">
            <h3>🚀 Advanced Topics</h3>
            <span class="level-badge advanced">Advanced</span>
            <p style="margin-top: 1rem;">Dive into CNNs, RNNs, attention mechanisms, and modern architectures.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    ## 🎓 Learning Path
    
    We recommend following this path for the best learning experience:
    
    1. **Tensor Basics** - Understand the fundamental data structure
    2. **Tensor Operations** - Learn how to manipulate tensors
    3. **Autograd** - Discover automatic differentiation
    4. **Activation Functions** - Explore non-linearities
    5. **Gradient Descent** - See optimization in action
    6. **Neural Networks** - Build and train your first network
    7. **Advanced Architectures** - Master CNNs, RNNs, and more
    
    ### 🌟 Features
    
    - ✅ Interactive animations that respond to your inputs
    - ✅ Side-by-side code and visualization
    - ✅ Adjustable parameters to see effects in real-time
    - ✅ Progressive difficulty from beginner to advanced
    - ✅ Practical examples and applications
    
    **Ready to start?** Choose a category from the sidebar! 👈
    """)

elif category == "🎯 Fundamentals":
    st.header("🎯 Fundamental Concepts")
    st.info("🚧 Tensor Basics page coming soon! This will include interactive tensor creation and manipulation.")
    
elif category == "🧠 Neural Networks":
    st.header("🧠 Neural Network Concepts")
    st.info("🚧 Neural Networks pages coming soon! Learn about layers, training, and optimization.")
    
elif category == "🚀 Advanced Topics":
    st.header("🚀 Advanced Topics")
    st.info("🚧 Advanced topics coming soon! Explore CNNs, RNNs, and attention mechanisms.")
    
elif category == "💡 Examples":
    st.header("💡 Practical Examples")
    st.info("🚧 Practical examples coming soon! Build real-world applications with PyTorch.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem 0;">
    Made with ❤️ using Streamlit and PyTorch | 
    <a href="https://pytorch.org/docs/stable/index.html" target="_blank">PyTorch Docs</a>
</div>
""", unsafe_allow_html=True)