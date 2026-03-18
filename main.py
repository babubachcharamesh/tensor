
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Page configuration - MUST be first Streamlit command
st.set_page_config(
    page_title="Tensor: From Riemann to AI",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mind-blowing design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');

    :root {
        --primary: #00d4ff;
        --secondary: #ff00ff;
        --accent: #ffff00;
        --dark: #0a0a0a;
        --glass: rgba(255, 255, 255, 0.05);
    }

    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        font-family: 'Rajdhani', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif;
        background: linear-gradient(90deg, var(--primary), var(--secondary), var(--accent));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 30px rgba(0, 212, 255, 0.3);
    }

    .hero-title {
        font-size: 4rem !important;
        font-weight: 900;
        text-align: center;
        animation: glow 3s ease-in-out infinite alternate;
    }

    @keyframes glow {
        from { text-shadow: 0 0 20px rgba(0, 212, 255, 0.5); }
        to { text-shadow: 0 0 40px rgba(255, 0, 255, 0.8), 0 0 60px rgba(0, 212, 255, 0.5); }
    }

    .timeline-card {
        background: var(--glass);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 212, 255, 0.1);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .timeline-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: conic-gradient(from 0deg, transparent, rgba(0, 212, 255, 0.1), transparent 30%);
        animation: rotate 4s linear infinite;
    }

    .timeline-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 20px 60px rgba(0, 212, 255, 0.3);
        border-color: var(--primary);
    }

    @keyframes rotate {
        100% { transform: rotate(360deg); }
    }

    .tensor-viz {
        background: linear-gradient(45deg, #1a1a2e, #0f3460);
        border-radius: 15px;
        padding: 1rem;
        border: 2px solid var(--primary);
    }

    .equation-box {
        background: rgba(0, 0, 0, 0.7);
        border-left: 4px solid var(--primary);
        padding: 1.5rem;
        border-radius: 0 15px 15px 0;
        font-family: 'Courier New', monospace;
        color: #00ff88;
        overflow-x: auto;
    }

    .link-button {
        display: inline-block;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        color: white !important;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        text-decoration: none;
        margin: 0.2rem;
        font-weight: 600;
        transition: all 0.3s;
        border: none;
        cursor: pointer;
    }

    .link-button:hover {
        transform: scale(1.1);
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.6);
    }

    .rank-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.2rem;
    }

    .future-card {
        background: linear-gradient(135deg, rgba(255,0,255,0.1), rgba(0,212,255,0.1));
        border: 2px dashed var(--secondary);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background: rgba(0,0,0,0.3);
        padding: 1rem;
        border-radius: 15px;
    }

    .stTabs [data-baseweb="tab"] {
        font-family: 'Orbitron', sans-serif;
        color: var(--primary) !important;
        font-size: 1.1rem;
    }

    .particle-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
    }

    .info-tooltip {
        cursor: help;
        border-bottom: 2px dotted var(--accent);
    }

    .comparison-table {
        background: var(--glass);
        border-radius: 15px;
        overflow: hidden;
    }

    .highlight-text {
        background: linear-gradient(120deg, rgba(0,212,255,0.3) 0%, rgba(255,0,255,0.3) 100%);
        padding: 0.2rem 0.5rem;
        border-radius: 5px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for interactivity
if 'current_era' not in st.session_state:
    st.session_state.current_era = 0
if 'show_math' not in st.session_state:
    st.session_state.show_math = True
if 'visualization_mode' not in st.session_state:
    st.session_state.visualization_mode = "3D"

# Sidebar controls with futuristic design
st.sidebar.markdown("""
    <h2 style="font-family: 'Orbitron'; color: #00d4ff;">⚡ Control Panel</h2>
""", unsafe_allow_html=True)

# Era selector with visual timeline
st.sidebar.markdown("### 🕰️ Time Travel")
era_options = [
    "1854: Riemann's Genesis",
    "1900: Ricci & Levi-Civita", 
    "1915: Einstein's Revolution",
    "1920s: Mathematical Formalization",
    "1960s: Computational Era",
    "2015: Deep Learning Explosion",
    "2024: Quantum Future"
]

selected_era = st.sidebar.selectbox("Jump to Era", era_options, index=st.session_state.current_era)
st.session_state.current_era = era_options.index(selected_era)

# Visualization toggles
st.sidebar.markdown("### 🎛️ Visualization")
st.session_state.show_math = st.sidebar.toggle("Show Mathematical Beauty", st.session_state.show_math)
st.session_state.visualization_mode = st.sidebar.radio("Tensor View", ["3D", "Network", "Abstract"])

# Search functionality
search_term = st.sidebar.text_input("🔍 Search Tensor Concepts", "")

# Main content with animated hero section
st.markdown("""
    <div style="text-align: center; padding: 3rem 0;">
        <h1 class="hero-title">TENSOR</h1>
        <p style="font-size: 1.5rem; color: #888; font-family: 'Rajdhani';">
            From Riemannian Geometry to Artificial Intelligence
        </p>
        <div style="margin-top: 2rem;">
            <span style="color: #00d4ff;">⚡ Multilinear</span> • 
            <span style="color: #ff00ff;">🔮 Covariant</span> • 
            <span style="color: #ffff00;">🌐 Universal</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# Interactive timeline data
timeline_data = {
    "1854: Riemann's Genesis": {
        "year": 1854,
        "title": "The Birth of Tensor Geometry",
        "icon": "🌌",
        "figure": "Bernhard Riemann (1826-1866)",
        "concept": "Riemannian Manifolds & Metric Tensor",
        "description": r"""
In his legendary habilitation lecture *"Über die Hypothesen, welche der Geometrie zu Grunde liegen"*, 
Riemann shattered Euclidean dogma by introducing spaces where geometry varies from point to point.

The **metric tensor** $g_{ij}$ was born—defining distances in curved spaces and laying the 
foundation for general relativity 61 years later.
""",
        "equation": r"ds^2 = g_{ij} dx^i dx^j",
        "links": {
            "📄 Original Paper (German)": "https://www.maths.tcd.ie/pub/HistMath/People/Riemann/Geom/Geom.pdf",
            "🎓 Riemann Biography": "https://www.britannica.com/biography/Bernhard-Riemann",
            "📚 Riemannian Geometry": "https://en.wikipedia.org/wiki/Riemannian_geometry",
            "🔬 Habilitation Lecture": "https://arxiv.org/abs/1312.3828"
        },
        "impact": "Created the mathematical language for curved spacetime",
        "visualization": "curved_surface"
    },

    "1900: Ricci & Levi-Civita": {
        "year": 1900,
        "title": "Absolute Differential Calculus",
        "icon": "📐",
        "figure": "Gregorio Ricci-Curbastro & Tullio Levi-Civita",
        "concept": "Systematic Tensor Calculus",
        "description": r"""
Ricci-Curbastro and his brilliant student Levi-Civita formalized **tensor calculus** 
(calcolo differenziale assoluto) in their landmark 1900 paper.

They established the transformation laws that make tensors **coordinate-independent** 
geometric objects—covariant under change of variables.
""",
        "equation": r"T'^{ij} = \frac{\partial x'^i}{\partial x^k} \frac{\partial x'^j}{\partial x^l} T^{kl}",
        "links": {
            "📖 Original Paper (French)": "https://gallica.bnf.fr/ark:/12148/bpt6k3105c/f444.item",
            "👨‍🏫 Ricci-Curbastro Bio": "https://www.britannica.com/biography/Gregorio-Ricci-Curbastro",
            "🔢 Levi-Civita Bio": "https://www.britannica.com/biography/Tullio-Levi-Civita",
            "📐 Tensor Calculus History": "https://mathshistory.st-andrews.ac.uk/HistTopics/Abstract_linear_spaces/"
        },
        "impact": "Provided the computational machinery for Einstein's field equations",
        "visualization": "coordinate_transform"
    },

    "1915: Einstein's Revolution": {
        "year": 1915,
        "title": "General Relativity: Tensors as Physical Reality",
        "icon": "🌟",
        "figure": "Albert Einstein (1879-1955)",
        "concept": "Einstein Field Equations",
        "description": r"""
Einstein learned tensor calculus from Marcel Grossmann and in November 1915, 
revealed that **gravity is geometry**. The Einstein field equations remain among 
the most beautiful in physics—ten coupled nonlinear PDEs describing spacetime curvature.

**Left side**: Geometry of spacetime (Einstein tensor $G_{\mu\nu}$)
**Right side**: Matter and energy (Stress-energy tensor $T_{\mu\nu}$)
""",
        "equation": r"G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}",
        "links": {
            "📜 Einstein's 1915 Papers": "https://einsteinpapers.press.princeton.edu/vol6-doc",
            "🎥 GR Visualization": "https://www.youtube.com/watch?v=jwPx2R7tRZY",
            "🔭 LIGO Gravitational Waves": "https://www.ligo.org",
            "📚 Einstein Archive": "https://albert-einstein.org/",
            "🌌 Event Horizon Telescope": "https://eventhorizontelescope.org/"
        },
        "impact": "Transformed tensors from mathematical abstraction to the structure of reality",
        "visualization": "spacetime_curvature"
    },

    "1920s: Mathematical Formalization": {
        "year": 1925,
        "title": "Abstract Algebra & Multilinear Maps",
        "icon": "🧮",
        "figure": "Hermann Weyl & Élie Cartan",
        "concept": "Multilinear Algebra & Fiber Bundles",
        "description": r"""
Mathematicians elevated tensors to abstract structures. The modern definition emerged:

> A **tensor of type (r,s)** is a multilinear functional on vector spaces and their duals.

Weyl's gauge theory and Cartan's moving frames unified:
- Vectors (contravariant, rank-1)
- Covectors (covariant, rank-1)  
- Matrices (rank-2)
- Higher-rank geometric objects
""",
        "equation": r"T: V^* \times \cdots \times V^* \times V \times \cdots \times V \rightarrow \mathbb{R}",
        "links": {
            "📖 Weyl's Space, Time, Matter": "https://archive.org/details/spacetimematter00weylrich",
            "🎓 Élie Cartan": "https://www.britannica.com/biography/Elie-Joseph-Cartan",
            "🔗 Fiber Bundle Theory": "https://ncatlab.org/nlab/show/fiber+bundle",
            "📚 Multilinear Algebra": "https://en.wikipedia.org/wiki/Multilinear_algebra"
        },
        "impact": "Established rigorous foundations for differential geometry and topology",
        "visualization": "fiber_bundle"
    },

    "1960s: Computational Era": {
        "year": 1965,
        "title": "Tensors Meet the Computer",
        "icon": "💻",
        "figure": "Continuum Mechanics & Numerical Relativity",
        "concept": "Computational Tensor Analysis",
        "description": r"""
The space age demanded tensor computation:

**Continuum Mechanics**: Stress ($\sigma_{ij}$), strain ($\epsilon_{ij}$), and stiffness ($C_{ijkl}$) 
tensors for aerospace materials.

**Numerical Relativity**: ADM formalism (1962) decomposed spacetime for computer evolution, 
enabling the first black hole simulations.

**Voigt notation** compressed tensor indices for efficient computation.
""",
        "equation": r"\sigma_{ij} = C_{ijkl} \epsilon_{kl}",
        "links": {
            "🚀 ADM Formalism Paper": "https://journals.aps.org/pr/abstract/10.1103/PhysRev.122.997",
            "⚙️ Continuum Mechanics": "https://en.wikipedia.org/wiki/Continuum_mechanics",
            "🔧 Voigt Notation": "https://en.wikipedia.org/wiki/Voigt_notation",
            "🖥️ Numerical Relativity": "https://einsteintoolkit.org/"
        },
        "impact": "Made tensor equations solvable for engineering and astrophysics",
        "visualization": "stress_strain"
    },

    "2015: Deep Learning Explosion": {
        "year": 2015,
        "title": "TensorFlow & The AI Renaissance",
        "icon": "🤖",
        "figure": "Google Brain Team",
        "concept": "Tensors as Multidimensional Arrays",
        "description": r"""
Google's **TensorFlow** (2015) repurposed "tensor" for computation. In ML context:

- **Rank-0**: Scalar (loss value)
- **Rank-1**: Vector (word embeddings)
- **Rank-2**: Matrix (images)
- **Rank-4**: Batches of video data

**PyTorch** (2016) and **JAX** (2018) added automatic differentiation and GPU acceleration.
TPUs (Tensor Processing Units) achieved 92 TOPS to 1.1 petaflops per chip.
""",
        "equation": r"y = f(\mathbf{W} \cdot \mathbf{x} + b)",
        "links": {
            "🔷 TensorFlow": "https://www.tensorflow.org/",
            "🔶 PyTorch": "https://pytorch.org/",
            "⚡ JAX": "https://jax.readthedocs.io/",
            "🧠 Google AI Blog": "https://ai.googleblog.com/2016/05/announcing-tensorflow-09-release.html",
            "💻 TPU Documentation": "https://cloud.google.com/tpu"
        },
        "impact": "Democratized tensor computation for machine learning at scale",
        "visualization": "neural_network"
    },

    "2024: Quantum Future": {
        "year": 2024,
        "title": "Quantum Tensors & The Next Frontier",
        "icon": "⚛️",
        "figure": "Quantum Gravity & Tensor Networks",
        "concept": "Tensor Networks & Quantum Computing",
        "description": r"""
**Current Frontiers**:

🔮 **Loop Quantum Gravity**: Spin networks with quantum geometric operators
🌌 **AdS/CFT Correspondence**: Holographic tensor networks (MERA)
⚡ **Quantum ML**: Variational quantum circuits as tensor networks
🧬 **Scientific ML**: Physics-informed neural networks (PINNs)

**Emerging**: Photonic tensor processors, neuromorphic computing, categorical tensor calculus
""",
        "equation": r"|\psi\rangle = \sum_{i_1...i_N} \text{Tr}(A^{i_1} \cdots A^{i_N}) |i_1...i_N\rangle",
        "links": {
            "⚛️ Loop Quantum Gravity": "https://loopquantumgravity.com/",
            "🌐 Tensor Network Repository": "https://tensornetwork.org/",
            "🔬 Quantum Tensor Networks": "https://arxiv.org/abs/2306.00001",
            "🧮 Categorical Quantum Mechanics": "https://arxiv.org/abs/0908.1787",
            "🚀 Future Computing": "https://www.nature.com/articles/s41586-023-06196-0"
        },
        "impact": "Unifying quantum information, gravity, and artificial intelligence",
        "visualization": "quantum_network"
    }
}

# Interactive era display
current_data = timeline_data[era_options[st.session_state.current_era]]

# Main display area with columns
col1, col2 = st.columns([2, 1])

with col1:
    # Use a container for the card to ensure styling
    st.markdown(fr"""
<div class="timeline-card">
    <h2 style="margin-top:0;">{current_data['icon']} {current_data['year']}: {current_data['title']}</h2>
    <h4 style="color: #00d4ff;">👤 {current_data['figure']}</h4>
    <div style="font-size: 1.1rem; line-height: 1.6; margin-top: 1rem;">
        {current_data['description'].strip()}
    </div>
</div>
""", unsafe_allow_html=True)

    # Mathematical equation display
    if st.session_state.show_math:
        st.markdown("""
            <div class="equation-box">
                <h4 style="color: #00d4ff; margin-top: 0;">📝 Defining Equation</h4>
            </div>
        """, unsafe_allow_html=True)
        st.latex(current_data['equation'])

    # Impact statement
    st.markdown(fr"""
<div style="background: rgba(255, 0, 255, 0.1); padding: 1.5rem; border-radius: 15px; border: 1px dashed #ff00ff;">
    <h4 style="color: #ff00ff; margin-top: 0;">🚀 Impact</h4>
    <p style="margin-bottom: 0;">{current_data['impact']}</p>
</div>
""", unsafe_allow_html=True)

with col2:
    # Dynamic tensor visualization based on era
    st.markdown("### 🎨 Tensor Visualization")

    if current_data['visualization'] == "curved_surface":
        # Riemann surface visualization
        theta = np.linspace(0, 2*np.pi, 50)
        phi = np.linspace(0, np.pi, 50)
        theta, phi = np.meshgrid(theta, phi)

        # Torus metric visualization
        R, r = 2, 1
        X = (R + r*np.cos(phi)) * np.cos(theta)
        Y = (R + r*np.cos(phi)) * np.sin(theta)
        Z = r * np.sin(phi)

        fig_data = {
            'type': 'surface',
            'x': X.tolist(), 'y': Y.tolist(), 'z': Z.tolist(),
            'colorscale': 'Viridis',
            'showscale': False
        }
        st.plotly_chart(go.Figure(data=[fig_data]), use_container_width=True)

    elif current_data['visualization'] == "neural_network":
        # Neural network nodes
        layers = [3, 5, 4, 2]
        nodes_x, nodes_y, nodes_z = [], [], []
        edge_x, edge_y, edge_z = [], [], []
        
        for i, nodes in enumerate(layers):
            for j in range(nodes):
                nodes_x.append(i)
                nodes_y.append(j - nodes/2)
                nodes_z.append(0)
                
                # Add edges to next layer
                if i < len(layers) - 1:
                    next_nodes = layers[i+1]
                    for k in range(next_nodes):
                        edge_x.extend([i, i+1, None])
                        edge_y.extend([j - nodes/2, k - next_nodes/2, None])
                        edge_z.extend([0, 0, None])

        fig = go.Figure()
        # Edges
        fig.add_trace(go.Scatter3d(x=edge_x, y=edge_y, z=edge_z, mode='lines', line=dict(color='rgba(100,100,100,0.2)', width=1), hoverinfo='none'))
        # Nodes
        fig.add_trace(go.Scatter3d(x=nodes_x, y=nodes_y, z=nodes_z, mode='markers', marker=dict(size=8, color='#00d4ff', symbol='circle', line=dict(color='white', width=1))))
        
        fig.update_layout(showlegend=False, scene=dict(xaxis_visible=False, yaxis_visible=False, zaxis_visible=False), margin=dict(l=0, r=0, b=0, t=0), height=300)
        st.plotly_chart(fig, use_container_width=True)

    else:
        # Default tensor rank visualization
        ranks = [0, 1, 2, 3, 4]
        names = ["Scalar", "Vector", "Matrix", "3-Tensor", "4-Tensor"]
        colors = ['#ff0000', '#00ff00', '#0000ff', '#ffff00', '#ff00ff']

        for rank, name, color in zip(ranks, names, colors):
            cols = st.columns(5)
            with cols[rank]:
                if rank == 0:
                    st.markdown(f"<div style='background:{color};width:30px;height:30px;border-radius:50%;margin:auto;'></div>", unsafe_allow_html=True)
                elif rank == 1:
                    st.markdown(f"<div style='background:{color};width:10px;height:60px;margin:auto;'></div>", unsafe_allow_html=True)
                elif rank == 2:
                    st.markdown(f"<div style='background:{color};width:60px;height:60px;margin:auto;opacity:0.7;'></div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div style='background:{color};width:60px;height:60px;margin:auto;opacity:{0.5-rank*0.1};border:2px solid {color};'></div>", unsafe_allow_html=True)
                st.markdown(f"<p style='text-align:center;font-size:0.8rem;'>{name}</p>", unsafe_allow_html=True)

# Links section with futuristic buttons
st.markdown("### 🔗 Essential Resources")
link_cols = st.columns(len(current_data['links']))
for idx, (label, url) in enumerate(current_data['links'].items()):
    with link_cols[idx]:
        st.markdown(f"<a href='{url}' target='_blank' class='link-button'>{label}</a>", unsafe_allow_html=True)

# Full timeline navigation
st.markdown("---")
st.markdown("### 🚀 Complete Timeline Navigation")

timeline_cols = st.columns(7)
for idx, (era_key, era_data) in enumerate(timeline_data.items()):
    with timeline_cols[idx]:
        is_active = idx == st.session_state.current_era
        bg_color = "#00d4ff" if is_active else "#333"
        text_color = "#000" if is_active else "#fff"

        if st.button(f"{era_data['icon']}\n{era_data['year']}", key=f"era_{idx}", 
                     help=era_data['title']):
            st.session_state.current_era = idx
            st.rerun()

        st.markdown(f"<div style='text-align:center;font-size:0.7rem;color:#888;'>{era_data['title'][:20]}...</div>", unsafe_allow_html=True)

# Advanced features section
st.markdown("---")

# Tabs for different perspectives
tab1, tab2, tab3, tab4 = st.tabs(["📊 Tensor Rank Comparison", "🔬 Mathematical Definitions", "🌐 Modern Applications", "🔮 Future Predictions"])

with tab1:
    st.markdown("### Understanding Tensor Ranks")

    st.markdown("""
| Rank | Name | Math Notation | ML Example | Physics Example | Components in 3D |
|:----:|------|:------------:|------------|-----------------|:----------------:|
| 0 | Scalar | $a$ | Loss value | Temperature | 1 |
| 1 | Vector | $v^i$ | Word embedding | Electric field | 3 |
| 2 | Matrix | $M_{ij}$ | Image (grayscale) | Stress tensor | 9 |
| 3 | 3-Tensor | $T_{ijk}$ | Color image | Piezoelectric tensor | 27 |
| 4 | 4-Tensor | $T_{ijkl}$ | Video batch | Elasticity tensor | 81 |
| n | n-Tensor | $T_{i_1 \\ldots i_n}$ | High-dim data | Field configurations | $3^n$ |
""")

    st.markdown(fr"""
<div style="background: rgba(0,212,255,0.1); padding: 1rem; border-radius: 10px; margin-top: 1rem;">
    <h4>💡 Key Insight</h4>
    <p>The number of indices indicates the tensor's rank. Each index ranges over the dimension of the space.
    A rank-2 tensor in 4D spacetime has 4×4=16 components, but symmetries often reduce independent components.</p>
</div>
""", unsafe_allow_html=True)

with tab2:
    st.markdown("### Rigorous Mathematical Definitions")

    definitions = {
        "Classical (Ricci)": {
            "def": "A tensor is a geometric object that transforms according to specific rules under coordinate changes.",
            "formula": r"T'^{i_1...i_r}_{j_1...j_s} = \frac{\partial x'^{i_1}}{\partial x^{k_1}}\cdots\frac{\partial x'^{i_r}}{\partial x^{k_r}} \frac{\partial x^{l_1}}{\partial x'^{j_1}}\cdots\frac{\partial x^{l_s}}{\partial x'^{j_s}} T^{k_1...k_r}_{l_1...l_s}"
        },
        "Modern (Multilinear)": {
            "def": "A (r,s)-tensor is a multilinear map from r copies of V* and s copies of V to the scalar field.",
            "formula": r"T \in \text{Multilin}(V^*\times r, V\times s; \mathbb{R}) \cong V^{\otimes r} \otimes (V^*)^{\otimes s}"
        },
        "Category Theory": {
            "def": "A tensor is a morphism in a symmetric monoidal category, represented by string diagrams.",
            "formula": r"\text{Hom}(I, A_1 \otimes \cdots \otimes A_n)"
        },
        "Computational (ML)": {
            "def": "A multidimensional array with arbitrary rank, supporting automatic differentiation.",
            "formula": r"T \in \mathbb{R}^{d_1 \times d_2 \times \cdots \times d_n}"
        }
    }

    for name, content in definitions.items():
        with st.expander(f"📖 {name} Definition"):
            st.markdown(f"**Concept**: {content['def']}")
            st.latex(content['formula'])

with tab3:
    st.markdown("### Modern Tensor Applications")

    applications = [
        ("🧠 Deep Learning", "Neural network weights, attention mechanisms, convolution kernels", "PyTorch, TensorFlow"),
        ("🌌 General Relativity", "Spacetime curvature, black hole simulations, gravitational waves", "Einstein Toolkit, NRPy"),
        ("⚛️ Quantum Computing", "Density matrices, quantum circuits, entanglement tensors", "Qiskit, Cirq, PennyLane"),
        ("🔧 Continuum Mechanics", "Finite element analysis, material science, fluid dynamics", "Abaqus, COMSOL"),
        ("📊 Data Science", "Multiway arrays, recommender systems, tensor decompositions", "TensorLy, scikit-tensor"),
        ("🎨 Computer Graphics", "Mesh deformation, texture mapping, ray tracing", "Blender, NVIDIA OptiX")
    ]

    for icon, desc, tools in applications:
        st.markdown(fr"""
<div style="background: rgba(255,255,255,0.05); padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 3px solid #00d4ff;">
    <h4>{icon}</h4>
    <p>{desc}</p>
    <p style="color: #888; font-size: 0.9rem;"><strong>Tools:</strong> {tools}</p>
</div>
""", unsafe_allow_html=True)

with tab4:
    st.markdown("### 🔮 The Next 50 Years of Tensors")

    predictions = [
        {
            "year": "2030",
            "title": "Quantum-Classical Hybrid",
            "desc": "Tensor networks running on quantum processors for chemistry simulation"
        },
        {
            "year": "2035", 
            "title": "Neuromorphic Tensors",
            "desc": "Analog in-memory tensor operations using memristor crossbars"
        },
        {
            "year": "2040",
            "title": "Holographic AI",
            "desc": "AdS/CFT-inspired neural architectures with built-in geometric constraints"
        },
        {
            "year": "2045",
            "title": "Spacetime Computing",
            "desc": "Processors that use physical spacetime geometry for tensor operations"
        },
        {
            "year": "2050",
            "title": "Unified Field ML",
            "desc": "Tensor frameworks unifying gravity, quantum fields, and learning theory"
        }
    ]

    for pred in predictions:
        st.markdown(fr"""
<div class="timeline-card future-card">
    <h3 style="color: #ff00ff;">{pred['year']}: {pred['title']}</h3>
    <p>{pred['desc']}</p>
</div>
""", unsafe_allow_html=True)

# Interactive tensor playground
st.markdown("---")
st.markdown("### 🎮 Interactive Tensor Playground")

play_col1, play_col2 = st.columns([1, 2])

with play_col1:
    st.markdown("#### Create Your Tensor")
    rank = st.slider("Tensor Rank", 0, 4, 2)
    dim = st.slider("Dimension", 2, 5, 3)

    # Generate random tensor
    shape = [dim] * rank if rank > 0 else [1]
    tensor = np.random.randn(*shape)

    st.write(f"Shape: {tensor.shape}")
    st.write(f"Elements: {tensor.size}")
    st.write(f"Memory: {tensor.nbytes} bytes")

with play_col2:
    st.markdown("#### Visualization")
    if rank == 0:
        st.metric("Scalar Value", f"{tensor.item():.4f}")
    elif rank == 1:
        st.bar_chart(tensor.flatten())
    elif rank == 2:
        fig = px.imshow(tensor, color_continuous_scale='viridis')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.write("Higher rank tensors shown as flattened heatmap:")
        st.bar_chart(tensor.flatten())

# Footer with comprehensive resources
st.markdown("---")
st.markdown(fr"""
<div style="text-align: center; padding: 2rem; background: rgba(0,0,0,0.3); border-radius: 15px;">
    <h3 style="font-family: 'Orbitron';">📚 Master Resource List</h3>
    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 1rem; margin-top: 1rem;">
        <a href="https://en.wikipedia.org/wiki/Tensor" class="link-button">Wikipedia: Tensor</a>
        <a href="https://mathworld.wolfram.com/Tensor.html" class="link-button">MathWorld</a>
        <a href="https://www.youtube.com/watch?v=f5liqUk0ZTw" class="link-button">3Blue1Brown Essence</a>
        <a href="https://arxiv.org/list/gr-qc/recent" class="link-button">arXiv General Relativity</a>
        <a href="https://pytorch.org/tutorials/" class="link-button">PyTorch Tutorials</a>
        <a href="https://www.tensorflow.org/guide/tensor" class="link-button">TensorFlow Guide</a>
        <a href="https://tensornetwork.org/" class="link-button">TensorNetwork.org</a>
        <a href="https://einsteinpapers.press.princeton.edu/" class="link-button">Einstein Papers</a>
    </div>
    <p style="margin-top: 2rem; color: #666; font-size: 0.9rem;">
        Created with ❤️ using Streamlit • Tensor: The Universal Language of Linear Relations
    </p>
</div>
""", unsafe_allow_html=True)

# Add JavaScript for interactivity
st.markdown("""
    <script>
        // Smooth scrolling for timeline
        document.querySelectorAll('.timeline-card').forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.style.transform = 'translateY(-10px) scale(1.02)';
            });
        });
    </script>
""", unsafe_allow_html=True)