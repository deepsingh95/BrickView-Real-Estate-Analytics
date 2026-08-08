import streamlit as st
import pandas as pd
from sqlalchemy import text
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from db_connection import get_connection

st.set_page_config(page_title="CRUD Operations", page_icon="🛠️", layout="wide")

st.markdown("""
<style>
    .section-title {
        font-size: 22px;
        font-weight: 700;
        color: #ff6b6b;
        margin: 20px 0 15px 0;
        padding-bottom: 8px;
        border-bottom: 2px solid #2d3748;
    }
    div.stButton > button {
        background-color: #ff6b6b !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 8px 20px !important;
    }
    div.stButton > button:hover {
        background-color: #ff4757 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("🛠️ CRUD Operations")

engine = get_connection()

# Table selector
table = st.selectbox("📁 Select Table", 
    ["listings", "agents", "sales", "buyers", "property_attributes"])

# Get columns
df_sample = pd.read_sql(f"SELECT * FROM {table} LIMIT 1", engine)
cols = df_sample.columns.tolist()
pk_col = cols[0]  # Primary key = first column

# ── READ ──
st.markdown("<div class='section-title'>📋 View Records</div>", unsafe_allow_html=True)

col_search, col_limit = st.columns([3, 1])
with col_search:
    search_val = st.text_input(f"🔍 Search by {pk_col} (leave empty to show all)", key="read_search")
with col_limit:
    limit = st.selectbox("Show rows", [25, 50, 100, 500], index=0)

if search_val:
    read_query = f"SELECT * FROM {table} WHERE {pk_col} = '{search_val}' LIMIT {limit}"
else:
    read_query = f"SELECT * FROM {table} LIMIT {limit}"

df = pd.read_sql(read_query, engine)
st.info(f"Showing **{len(df)}** records from **{table}**")
st.dataframe(df, use_container_width=True)

st.divider()

# ── CREATE ──
st.markdown("<div class='section-title'>➕ Add New Record</div>", unsafe_allow_html=True)

with st.expander("Click to Add New Record"):
    new_values = {}
    
    # Show fields in 3 columns
    field_cols = st.columns(3)
    for i, col in enumerate(cols):
        with field_cols[i % 3]:
            new_values[col] = st.text_input(f"{col}", key=f"add_{col}")

    if st.button("💾 Insert Record", key="insert_btn"):
        if all(v.strip() != "" for v in new_values.values()):
            try:
                columns = ", ".join(new_values.keys())
                values = ", ".join([f"'{v}'" for v in new_values.values()])
                insert_query = f"INSERT INTO {table} ({columns}) VALUES ({values})"
                with engine.connect() as conn:
                    conn.execute(text(insert_query))
                    conn.commit()
                st.success("✅ Record inserted successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {e}")
        else:
            st.warning("⚠️ Please fill all fields before inserting.")

st.divider()

# ── UPDATE ──
st.markdown("<div class='section-title'>✏️ Update Record</div>", unsafe_allow_html=True)

with st.expander("Click to Update a Record"):
    st.write(f"**Step 1**: Enter the {pk_col} to search")
    
    search_pk = st.text_input(
        f"Enter {pk_col} to find record", 
        key="update_search_pk",
        placeholder=f"e.g. L00001"
    )
    
    if st.button("🔍 Find Record", key="find_btn"):
        if search_pk.strip():
            result = pd.read_sql(
                f"SELECT * FROM {table} WHERE {pk_col} = '{search_pk}'", 
                engine
            )
            if len(result) > 0:
                st.session_state["update_record"] = result.iloc[0].to_dict()
                st.session_state["update_table"] = table
                st.success(f"✅ Record found!")
            else:
                st.error(f"❌ No record found with {pk_col} = '{search_pk}'")
                st.session_state.pop("update_record", None)
        else:
            st.warning("⚠️ Please enter a value to search.")

    # Show editable fields if record found
    if "update_record" in st.session_state and st.session_state.get("update_table") == table:
        record = st.session_state["update_record"]
        
        st.write("**Step 2**: Edit the fields below")
        st.dataframe(pd.DataFrame([record]), use_container_width=True)
        
        updated_values = {}
        edit_cols = st.columns(3)
        
        for i, (col_name, col_val) in enumerate(record.items()):
            if col_name == pk_col:
                continue  # Skip primary key
            with edit_cols[i % 3]:
                updated_values[col_name] = st.text_input(
                    f"{col_name}",
                    value=str(col_val) if col_val is not None else "",
                    key=f"upd_{col_name}"
                )
        
        if st.button("💾 Save Changes", key="save_btn"):
            try:
                set_clause = ", ".join([
                    f"{k} = '{v}'" for k, v in updated_values.items()
                ])
                update_query = f"UPDATE {table} SET {set_clause} WHERE {pk_col} = '{record[pk_col]}'"
                with engine.connect() as conn:
                    conn.execute(text(update_query))
                    conn.commit()
                st.success("✅ Record updated successfully!")
                st.session_state.pop("update_record", None)
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error: {e}")

st.divider()

# ── DELETE ──
st.markdown("<div class='section-title'>🗑️ Delete Record</div>", unsafe_allow_html=True)

with st.expander("Click to Delete a Record"):
    st.warning("⚠️ This action is permanent and cannot be undone!")
    
    del_pk = st.text_input(
        f"Enter {pk_col} to delete",
        key="delete_pk",
        placeholder=f"e.g. L00001"
    )
    
    if st.button("🔍 Preview Record", key="preview_del_btn"):
        if del_pk.strip():
            preview = pd.read_sql(
                f"SELECT * FROM {table} WHERE {pk_col} = '{del_pk}'",
                engine
            )
            if len(preview) > 0:
                st.dataframe(preview, use_container_width=True)
                st.session_state["delete_pk_val"] = del_pk
                st.session_state["delete_table"] = table
            else:
                st.error(f"❌ No record found with {pk_col} = '{del_pk}'")
        else:
            st.warning("⚠️ Please enter a value.")

    if "delete_pk_val" in st.session_state and st.session_state.get("delete_table") == table:
        st.error(f"⚠️ Are you sure you want to delete {pk_col} = '{st.session_state['delete_pk_val']}'?")
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🗑️ Yes, Delete", key="confirm_del_btn"):
                try:
                    del_query = f"DELETE FROM {table} WHERE {pk_col} = '{st.session_state['delete_pk_val']}'"
                    with engine.connect() as conn:
                        conn.execute(text(del_query))
                        conn.commit()
                    st.success("✅ Record deleted successfully!")
                    st.session_state.pop("delete_pk_val", None)
                    st.session_state.pop("delete_table", None)
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {e}")
        with c2:
            if st.button("❌ Cancel", key="cancel_del_btn"):
                st.session_state.pop("delete_pk_val", None)
                st.session_state.pop("delete_table", None)
                st.rerun()