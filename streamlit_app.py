import streamlit as st
import sympy as sp

st.set_page_config(
    page_title="RiehmanHypothesizin",
    page_icon="🌎",
)

st.title("Riemann Hypothesis Eigenvalue Explorer")

matrix = sp.Matrix([
    [1, 6],
    [1, 7],
])

st.subheader("Matrix")
st.latex(sp.latex(matrix))

eigenpairs = matrix.eigenvects()
eigenvals = matrix.eigenvals()

st.subheader("Eigenvalues")
for eigenvalue, multiplicity in eigenvals.items():
    st.write(
        f"**Exact:** `{sp.N(eigenvalue, 12)}`  "
        f"**Approximate:** `{float(eigenvalue):.12g}`  "
        f"**Multiplicity:** {multiplicity}"
    )

with st.expander("Eigenvectors"):
    for eigenvalue, multiplicity, eigenvectors in eigenpairs:
        st.write(f"Eigenvalue: `{sp.N(eigenvalue, 12)}`")
        st.write(f"Multiplicity: {multiplicity}")

        for eigenvector in eigenvectors:
            st.latex(sp.latex(sp.Matrix(eigenvector)))
