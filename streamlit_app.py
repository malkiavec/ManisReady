import streamlit as st
import pandas as pd
import math
from pathlib import Path

# Set the title and favicon that appear in the Browser's tab bar.
st.set_page_config(
    page_title='RiehmanHypothesizin',
    page_icon=':earth_americas:',) # This is an emoji shortcode. Could be a URL too.

import numpy as np
import sympy as sp

A = sp.Matrix([[1, 6], [1, 7]])
eigenvals = A.eigenvals()
print("Exact eigenvalues:", eigenvals)

evals_float = [complex(k).real for k in eigenvals.keys()]
print("Approximate eigenvalues:", evals_float)
