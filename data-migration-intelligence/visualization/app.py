import streamlit as st
import json
import pandas as pd
import os
# Page config
st.set_page_config(
    page_title="AI-Powered Data Migration",
    layout="wide"
)

st.title("🧠 AI-Powered Intelligent Data Migration")
st.caption("Explainable • Auditable • Enterprise-ready")

# -------- Load Data --------


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(BASE_DIR, "mapping", "mapping_output.json")) as f:
    mappings = json.load(f)

with open(os.path.join(BASE_DIR, "validation", "validation_report.json")) as f:
    validation = json.load(f)

mapping_df = pd.DataFrame(mappings)

# -------- Layout --------
col1, col2 = st.columns(2)

# -------- Column Mapping Section --------
with col1:
    st.subheader("🔗 Column Mapping Intelligence")

    st.dataframe(
        mapping_df,
        width="stretch"
    )

    st.markdown("**Legend**")
    st.markdown("- 🎯 High confidence: > 0.8")
    st.markdown("- ⚠️ Medium confidence: 0.6 – 0.8")
    st.markdown("- ❌ Unmapped columns")

# -------- Validation Section --------
with col2:
    st.subheader("✅ Migration Validation & Audit")

    status = validation["status"]
    if status == "PASS":
        st.success("Migration Status: PASS ✅")
    else:
        st.error("Migration/component: FAIL ❌")

    st.markdown("### 📊 Row Count Check")
    st.json(validation["row_count"])

    st.markdown("### 🚨 NULL Value Check")
    st.json(validation["null_counts"])

    st.markdown("### 🔁 Duplicate Primary Keys")
    st.write(validation["duplicate_primary_keys"])

# -------- Explainability --------
st.markdown("---")
st.subheader("🧾 Explainability Layer")

for m in mappings:
    if m["target_column"]:
        st.write(
            f"• **{m['source_column']} → {m['target_column']}** "
            f"(confidence: `{m['confidence']}`) — {m['reason']}"
        )
    else:
        st.write(
            f"• **{m['source_column']}** → ❌ Unmapped"
        )

st.markdown("---")
st.caption("Built for enterprise-grade data modernization | Hackathon Demo")
