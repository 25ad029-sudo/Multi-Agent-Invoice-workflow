
import streamlit as st
import json
import os
import tempfile
import pandas as pd
from datetime import datetime

from orchestrator_agent import OrchestratorAgent


# PAGE CONFIGURATION
st.set_page_config(
    page_title="PDL | Premium Invoice Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# SESSION STORAGE
if "invoice_history" not in st.session_state:
    st.session_state.invoice_history = []


# PREMIUM CSS
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f3f6fc;
}

.main .block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101b35, #1c3155);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #101b35, #245a98, #397bc1);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(24,55,100,.15);
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #dbeafe;
    font-size: 14px;
}

/* METRIC CARDS */

.metric-card {
    background: white;
    border: 1px solid #e5eaf2;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(20,40,80,.05);
}

.metric-icon {
    font-size: 27px;
}

.metric-title {
    color: #64748b;
    font-size: 13px;
    font-weight: 600;
    margin-top: 8px;
}

.metric-value {
    color: #172b4d;
    font-size: 31px;
    font-weight: 800;
    margin-top: 5px;
}

.metric-description {
    color: #94a3b8;
    font-size: 11px;
}

/* SECTION */

.section-heading {
    color: #172b4d;
    font-size: 22px;
    font-weight: 750;
    margin-top: 28px;
    margin-bottom: 15px;
}

/* PANELS */

.panel {
    background: white;
    border: 1px solid #e5eaf2;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 15px;
}

/* BUTTONS */

.stButton button {
    border-radius: 10px;
    min-height: 43px;
    font-weight: 600;
}

.stDownloadButton button {
    border-radius: 10px;
    font-weight: 600;
}

/* UPLOADER */

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #6b8db8;
    border-radius: 14px;
    padding: 15px;
}

/* DATA TABLE */

[data-testid="stDataFrame"] {
    border-radius: 12px;
}

/* INPUTS */

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

</style>
""", unsafe_allow_html=True)


# HELPER FUNCTIONS

def get_history():
    return st.session_state.invoice_history


def get_status(item):
    return item["resolution"]["status"]


def metric_card(icon, title, value, description):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-description">{description}</div>
    </div>
    """, unsafe_allow_html=True)


def create_dataframe(items):

    rows = []

    for item in items:

        rows.append({
            "Invoice Number": item["invoice"]["invoice_number"],
            "PO Number": item.get("po_number", "-"),
            "Quantity": item["invoice"]["quantity"],
            "Amount": item["invoice"]["amount"],
            "Validation": item["validation"]["status"],
            "Resolution": item["resolution"]["status"],
            "Date": item.get("processed_at", "-")
        })

    return pd.DataFrame(rows)


# SIDEBAR NAVIGATION

with st.sidebar:

    st.markdown("""
    <div style="padding:15px 0 20px 0;">
        <div style="font-size:34px;font-weight:800;">
            📊 PDL
        </div>
        <div style="font-size:11px;letter-spacing:2px;color:#b9c9df;">
            PREMIUM INVOICE PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Invoice Processing",
            "Validation Centre",
            "Investigation Centre",
            "Resolution Centre",
            "Invoice History",
            "Reports"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")
    st.success("Processing System Ready")

    st.divider()

    st.caption("PDL Enterprise Edition")
    st.caption("Version 2.0")


# COMMON STATISTICS

history = get_history()

total = len(history)

approved = sum(
    1 for item in history
    if get_status(item) == "Approved"
)

rejected = sum(
    1 for item in history
    if get_status(item) == "Rejected"
)

pending = total - approved - rejected


# =====================================
# DASHBOARD
# =====================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to PDL Workspace 👋</h1>
        <p>Intelligent Multi-Agent Invoice Processing Platform</p>
        <p>Manage, validate and monitor your invoices in one place.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Business Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "📄", "Total Invoices",
            total, "Total processed invoices"
        )

    with c2:
        metric_card(
            "✅", "Approved",
            approved, "Successfully approved"
        )

    with c3:
        metric_card(
            "⏳", "Pending",
            pending, "Require further review"
        )

    with c4:
        metric_card(
            "❌", "Rejected",
            rejected, "Rejected invoices"
        )

    st.markdown(
        '<div class="section-heading">Analytics & Performance</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.3, 1])

    with left:

        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )

        st.markdown("#### Invoice Status Distribution")

        if total > 0:

            chart_data = pd.DataFrame({
                "Status": ["Approved", "Pending", "Rejected"],
                "Invoices": [approved, pending, rejected]
            })

            st.bar_chart(
                chart_data.set_index("Status"),
                use_container_width=True
            )

        else:
            st.info("Process invoices to view analytics.")

        st.markdown('</div>', unsafe_allow_html=True)

    with right:

        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )

        st.markdown("#### Processing Performance")

        approval_rate = (
            approved / total * 100 if total > 0 else 0
        )

        st.metric(
            "Approval Rate",
            f"{approval_rate:.1f}%"
        )

        st.progress(approval_rate / 100)

        st.metric("Total Processed", total)

        st.metric("Pending Review", pending)

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Recent Invoice Activities</div>',
        unsafe_allow_html=True
    )

    if history:

        st.dataframe(
            create_dataframe(list(reversed(history))[:10]),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No invoice activities yet. Upload your first invoice."
        )

    st.markdown(
        '<div class="section-heading">Quick Access</div>',
        unsafe_allow_html=True
    )

    q1, q2, q3 = st.columns(3)

    with q1:
        st.markdown("### 📤 Invoice Processing")
        st.caption("Upload and process invoice documents.")

    with q2:
        st.markdown("### 🔍 Validation Centre")
        st.caption("Review invoice discrepancies.")

    with q3:
        st.markdown("### 📑 Reports")
        st.caption("Access invoice reports and exports.")


# =====================================
# INVOICE PROCESSING
# =====================================

elif page == "Invoice Processing":

    st.title("📤 Smart Invoice Processing")

    st.caption(
        "Upload your invoice and select the corresponding Purchase Order."
    )

    uploaded_file = st.file_uploader(
        "Drag and drop your invoice PDF here",
        type=["pdf"]
    )

    if uploaded_file:

        st.success("Invoice uploaded successfully!")

        left, right = st.columns(2)

        with left:

            st.markdown("### 📄 Uploaded Document")

            st.write(uploaded_file.name)

            st.caption(
                f"File Size: {uploaded_file.size / 1024:.2f} KB"
            )

        with right:

            st.markdown("### ⚙️ Processing Configuration")

            try:

                with open("purchase_orders.json", "r") as file:
                    purchase_orders = json.load(file)

                po_number = st.selectbox(
                    "Select Purchase Order",
                    list(purchase_orders.keys())
                )

                po = purchase_orders[po_number]

                st.write("PO Number:", po["po_number"])
                st.write("Expected Quantity:", po["quantity"])
                st.write(
                    "Expected Amount:",
                    f"₹{po['amount']:,.2f}"
                )

            except Exception as e:

                st.error(f"Unable to load Purchase Orders: {e}")
                po_number = None

        st.divider()

        if po_number and st.button(
            "🚀 Start Invoice Processing",
            type="primary",
            use_container_width=True
        ):

            temp_path = None

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                agent = OrchestratorAgent()

                purchase_order = agent.load_purchase_order(po_number)

                with st.status(
                    "Processing invoice...",
                    expanded=True
                ) as status_box:

                    st.write("📄 Invoice Reader")
                    st.write("🛡️ Validation Agent")
                    st.write("🔍 Investigation Agent")
                    st.write("📋 Resolution Agent")

                    result = agent.run_workflow(
                        temp_path,
                        purchase_order
                    )

                    status_box.update(
                        label="Invoice processing completed!",
                        state="complete",
                        expanded=False
                    )

                result["filename"] = uploaded_file.name
                result["po_number"] = po_number

                result["processed_at"] = datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                )

                st.session_state.invoice_history.append(result)

                st.success("Invoice processed successfully!")

                st.markdown("### Processing Outcome")

                a, b, c = st.columns(3)

                a.metric(
                    "Invoice Number",
                    result["invoice"]["invoice_number"]
                )

                b.metric(
                    "Validation",
                    result["validation"]["status"]
                )

                c.metric(
                    "Final Status",
                    result["resolution"]["status"]
                )

                st.info(result["resolution"]["action"])

            except Exception as e:

                st.error(f"Processing Error: {e}")

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)


# =====================================
# VALIDATION CENTRE
# =====================================

elif page == "Validation Centre":

    st.title("🛡️ Validation Centre")

    st.caption("Invoice and Purchase Order comparison")

    if history:

        for item in reversed(history):

            validation = item["validation"]

            with st.expander(
                f"Invoice {validation['invoice_number']} | {validation['status']}",
                expanded=True
            ):

                left, right = st.columns(2)

                with left:

                    st.markdown("### Invoice Details")

                    st.write(
                        "Invoice Number:",
                        validation["invoice_number"]
                    )

                    st.write(
                        "Quantity:",
                        validation["invoice_quantity"]
                    )

                    st.write(
                        "Amount:",
                        f"₹{validation['invoice_amount']:,.2f}"
                    )

                with right:

                    st.markdown("### Purchase Order Details")

                    st.write(
                        "PO Number:",
                        validation["po_number"]
                    )

                    st.write(
                        "Quantity:",
                        validation["po_quantity"]
                    )

                    st.write(
                        "Amount:",
                        f"₹{validation['po_amount']:,.2f}"
                    )

                st.divider()

                if validation["status"] == "Valid":

                    st.success("All validation checks passed.")

                else:

                    st.error("Discrepancies detected.")

                    for error in validation["errors"]:
                        st.warning(error)

    else:

        st.info("No validation records available.")


# =====================================
# INVESTIGATION CENTRE
# =====================================

elif page == "Investigation Centre":

    st.title("🔍 Investigation Centre")

    st.caption("Detailed invoice discrepancy analysis")

    if history:

        for item in reversed(history):

            report = item["investigation"]

            with st.container(border=True):

                st.subheader(
                    "Invoice: " + item["invoice"]["invoice_number"]
                )

                c1, c2 = st.columns(2)

                c1.metric(
                    "Quantity Difference",
                    report["quantity_difference"]
                )

                c2.metric(
                    "Amount Difference",
                    f"₹{report['amount_difference']:,.2f}"
                )

                st.markdown("### Investigation Findings")

                st.write("📦", report["quantity_finding"])

                st.write("💰", report["amount_finding"])

                st.info(
                    "Recommendation: Send discrepancy for resolution."
                )

    else:

        st.info("No investigation records available.")


# =====================================
# RESOLUTION CENTRE
# =====================================

elif page == "Resolution Centre":

    st.title("📋 Resolution Centre")

    st.caption("Final decisions and recommended actions")

    if history:

        for item in reversed(history):

            resolution = item["resolution"]

            with st.container(border=True):

                st.subheader(
                    "Invoice: " + item["invoice"]["invoice_number"]
                )

                if resolution["status"] == "Approved":

                    st.success(resolution["status"])

                else:

                    st.warning(resolution["status"])

                st.markdown("### Decision")

                st.write(resolution["decision"])

                st.markdown("### Recommended Action")

                st.info(resolution["action"])

                st.write(
                    "Final Status:",
                    resolution["status"]
                )

    else:

        st.info("No resolution records available.")


# =====================================
# INVOICE HISTORY
# =====================================

elif page == "Invoice History":

    st.title("📚 Invoice History")

    st.caption("Search and filter previously processed invoices.")

    if history:

        search = st.text_input(
            "🔎 Search Invoice Number"
        )

        statuses = sorted(
            set(get_status(item) for item in history)
        )

        selected_status = st.selectbox(
            "Filter by Status",
            ["All"] + statuses
        )

        filtered = []

        for item in history:

            invoice_number = item["invoice"]["invoice_number"]

            matches_search = (
                search.lower() in invoice_number.lower()
            )

            matches_status = (
                selected_status == "All"
                or get_status(item) == selected_status
            )

            if matches_search and matches_status:

                filtered.append(item)

        if filtered:

            st.dataframe(
                create_dataframe(filtered),
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                f"Showing {len(filtered)} matching invoices"
            )

        else:

            st.warning("No matching invoices found.")

    else:

        st.info("Invoice history is empty.")


# =====================================
# REPORTS
# =====================================

elif page == "Reports":

    st.title("📑 Reports & Exports")

    st.caption("Manage and download invoice processing reports.")

    if history:

        statuses = sorted(
            set(get_status(item) for item in history)
        )

        report_filter = st.selectbox(
            "Filter Reports",
            ["All"] + statuses
        )

        filtered = [
            item for item in history
            if report_filter == "All"
            or get_status(item) == report_filter
        ]

        st.markdown("### Report Overview")

        st.metric(
            "Available Reports",
            len(filtered)
        )

        if filtered:

            st.download_button(
                "⬇️ Download All Reports (JSON)",
                data=json.dumps(filtered, indent=4),
                file_name="PDL_All_Invoice_Reports.json",
                mime="application/json"
            )

            csv_data = create_dataframe(filtered).to_csv(
                index=False
            )

            st.download_button(
                "⬇️ Export Invoice Records (CSV)",
                data=csv_data,
                file_name="PDL_Invoice_History.csv",
                mime="text/csv"
            )

            st.divider()

            for index, item in enumerate(filtered, 1):

                with st.expander(
                    f"Report {index} - {item['invoice']['invoice_number']}"
                ):

                    st.write(
                        "Validation:",
                        item["validation"]["status"]
                    )

                    st.write(
                        "Decision:",
                        item["resolution"]["decision"]
                    )

                    st.write(
                        "Action:",
                        item["resolution"]["action"]
                    )

                    st.write(
                        "Final Status:",
                        get_status(item)
                    )

                    st.download_button(
                        "Download Individual JSON",
                        data=json.dumps(item, indent=4),
                        file_name=f"PDL_Report_{index}.json",
                        mime="application/json",
                        key=f"download_{index}"
                    )

    else:

        st.info("No reports available. Process an invoice first.")
