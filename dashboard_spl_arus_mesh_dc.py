import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="SPL Arus Mesh DC", page_icon="", layout="wide")

# Matriks dan vektor sesuai soal/portofolio kelompok
A_default = np.array([
    [10, -2,  0, -1],
    [-2, 12, -3,  0],
    [ 0, -3, 11, -2],
    [-1,  0, -2,  9]
], dtype=float)

b_default = np.array([12, 0, 6, 3], dtype=float)

st.title("⚡ Dashboard Penyelesaian SPL")
st.subheader("Analisis Arus pada Rangkaian Listrik DC 4 Arus Mesh")
st.markdown("""
Dashboard ini menyelesaikan sistem persamaan linear berdasarkan Hukum Tegangan
Kirchhoff (KVL). Variabel x₁, x₂, x₃, dan x₄ menyatakan arus mesh dalam Ampere.
Model yang digunakan adalah A x = b.
""")

# Panel input
with st.sidebar:
    st.header("Pengaturan model")
    st.caption("Nilai awal mengikuti matriks pada soal kelompok.")
    edit = st.checkbox("Edit nilai matriks dan tegangan", value=False)

    if edit:
        st.markdown("**Matriks koefisien A (Ω)**")
        A = np.array([
            [st.number_input(f"A baris {i+1}, kolom {j+1}",
                             value=float(A_default[i, j]), step=1.0,
                             key=f"a_{i}_{j}")
             for j in range(4)] for i in range(4)
        ], dtype=float)
        st.markdown("**Vektor tegangan b (V)**")
        b = np.array([
            st.number_input(f"b{i+1}", value=float(b_default[i]),
                            step=1.0, key=f"b_{i}")
            for i in range(4)
        ], dtype=float)
    else:
        A, b = A_default.copy(), b_default.copy()

    st.divider()
    st.caption("Satuan koefisien: Ω | Satuan tegangan: V | Satuan arus: A")

# Menampilkan model
left, right = st.columns([1.35, 1])
with left:
    st.markdown("### 1. Matriks koefisien A")
    st.dataframe(
        pd.DataFrame(A, index=["Persamaan 1", "Persamaan 2",
                               "Persamaan 3", "Persamaan 4"],
                     columns=["x₁", "x₂", "x₃", "x₄"]),
        use_container_width=True
    )
with right:
    st.markdown("### 2. Vektor tegangan b")
    st.write("b (Volt):", ", ".join(f"{value:g}" for value in b))
    st.markdown("### 3. Variabel")
    st.write("x₁, x₂, x₃, dan x₄ adalah arus pada masing-masing mesh (Ampere).")

def format_equation(coefficients, result):
    terms = [("-" if value < 0 else "+", f"{abs(value):g}x{index + 1}")
             for index, value in enumerate(coefficients)]
    first_sign, first_term = terms[0]
    equation = f"-{first_term}" if first_sign == "-" else first_term
    equation += "".join(f" {sign} {term}" for sign, term in terms[1:])
    return f"{equation} = {result:g}"


st.markdown("### Sistem persamaan linear")
st.text("\n".join(format_equation(A[row], b[row]) for row in range(4)))

st.divider()
st.markdown("## 4. Perhitungan solusi SPL")

if st.button("Hitung solusi SPL", type="primary"):
    try:
        detA = float(np.linalg.det(A))
        rankA = int(np.linalg.matrix_rank(A))
        augmented_rank = int(np.linalg.matrix_rank(np.column_stack((A, b))))

        if rankA == augmented_rank:
            if rankA == A.shape[1]:
                x = np.linalg.solve(A, b)
                residual = A @ x - b
                residual_norm = float(np.linalg.norm(residual))

                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Determinan A", f"{detA:.4f}")
                m2.metric("Rank A", str(rankA))
                m3.metric("Rank [A | b]", str(augmented_rank))
                m4.metric("Status SPL", "Solusi tunggal")

                st.success("SPL konsisten dan memiliki solusi tunggal karena rank A dan rank [A | b] sama dengan 4.")

                st.markdown("### Hasil arus pada setiap mesh")
                names = ["x₁ — Mesh 1 (kiri atas)", "x₂ — Mesh 2 (kanan atas)",
                         "x₃ — Mesh 3 (kanan bawah)", "x₄ — Mesh 4 (kiri bawah)"]
                result_df = pd.DataFrame({
                    "Arus mesh": names,
                    "Arus (Ampere)": x,
                    "Arus (miliampere)": x * 1000
                })
                st.dataframe(
                    result_df.style.format({
                        "Arus (Ampere)": "{:.6f}",
                        "Arus (miliampere)": "{:.3f}"
                    }),
                    use_container_width=True,
                    hide_index=True
                )
                st.info("Solusi: " + ", ".join(
                    f"x{index + 1} = {value:.6f} A"
                    for index, value in enumerate(x)
                ))

                chart_df = pd.DataFrame({"Arus (A)": x},
                                        index=["x₁", "x₂", "x₃", "x₄"])
                st.bar_chart(chart_df)

                st.markdown("### 5. Verifikasi hasil")
                st.write("Solusi dimasukkan kembali ke persamaan untuk menghitung A x.")
                Ax = A @ x
                verify_df = pd.DataFrame({
                    "Persamaan": ["1", "2", "3", "4"],
                    "Hasil A x": Ax,
                    "Nilai b": b,
                    "Residual (A x − b)": residual
                })
                st.dataframe(
                    verify_df.style.format({
                        "Hasil A x": "{:.8f}",
                        "Nilai b": "{:.8f}",
                        "Residual (A x − b)": "{:.2e}"
                    }),
                    use_container_width=True,
                    hide_index=True
                )
                st.metric("Ukuran selisih hasil dengan b", f"{residual_norm:.3e}")
                if residual_norm < 1e-9:
                    st.success("Verifikasi berhasil: hasil perhitungan memenuhi persamaan.")
                else:
                    st.warning("Selisih hasil masih cukup besar. Periksa kembali input matriks.")
            else:
                st.warning("SPL konsisten, tetapi tidak memiliki solusi tunggal (terdapat variabel bebas).")
                st.write(f"Rank A = {rankA}, rank [A | b] = {augmented_rank}.")
        else:
            st.error("SPL tidak konsisten karena rank A berbeda dengan rank [A | b].")
            st.write(f"Rank A = {rankA}, rank [A | b] = {augmented_rank}.")
    except np.linalg.LinAlgError:
        st.error("Perhitungan gagal. Matriks mungkin singular atau input tidak valid.")

st.divider()
st.markdown("## 6. Interpretasi fisik")
st.write("""
- x₁, x₂, x₃, dan x₄ adalah arus pada empat loop (mesh) rangkaian.
- Nilai arus positif menunjukkan arah arus sesuai arah asumsi pada gambar rangkaian.
- Jika hasil suatu arus negatif, arah arus sebenarnya berlawanan dengan arah asumsi.
- Residual mendekati nol menunjukkan bahwa solusi numerik memenuhi persamaan SPL.
""")
st.caption("Metode numerik: penyelesaian sistem linear menggunakan NumPy. "
           "Langkah OBE/RREF manual tetap perlu dijelaskan pada laporan portofolio.")
