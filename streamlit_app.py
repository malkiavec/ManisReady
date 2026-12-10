import streamlit as st
import sympy as sp

st.set_page_config(
    page_title="RiehmanHypothesizin",
    page_icon="🌎",
)

st.title("Riemann Hypothesis Eigenvalue Explorer")

A = sp.Matrix([[1, 6], [1, 7]])
lambda_symbol = sp.symbols("\\lambda")
eigenvals = A.eigenvals()

st.subheader("Matrix")
st.latex(sp.latex(A))

st.subheader("Eigenvalues")
for eigenvalue in sorted(eigenvals, key=lambda value: float(sp.N(value))):
    approximate = float(sp.N(eigenvalue, 12))
    st.latex(
        rf"{sp.latex(eigenvalue)} \approx {approximate:.3f}"
    )

st.subheader("Step-by-step calculation")
st.markdown("**1. Set up the characteristic equation:**")
st.latex(r"\det(A - \lambda I) = 0")
st.latex(r"\det\begin{pmatrix}1-\lambda & 6\\1 & 7-\lambda\end{pmatrix}=0")

st.markdown("**2. Compute the determinant:**")
st.latex(
    r"(1-\lambda)(7-\lambda)-6=0"
    r"\quad\Longrightarrow\quad"
    r"\lambda^2-8\lambda+1=0"
)

st.markdown("**3. Solve the quadratic equation:**")
st.latex(r"\lambda = \frac{8 \pm \sqrt{(-8)^2-4(1)(1)}}{2}")
st.latex(r"\lambda = \frac{8 \pm \sqrt{60}}{2} = 4 \pm \sqrt{15}")
