import streamlit as st
from streamlit_option_menu import option_menu
import requests

st.set_page_config(page_title="LeaveFlow", page_icon="🚀", layout="wide")

API_URL = "http://127.0.0.1:8000"

# ---------------- CUSTOM CSS ----------------

st.markdown(
    """
<style>

.main {
    background-color: #0f172a;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.card {
    background: rgba(30,41,59,0.85);
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.1);
}

.metric-number {
    font-size: 36px;
    font-weight: bold;
    color: #8b5cf6;
}

.metric-label {
    font-size: 16px;
    color: #cbd5e1;
}

.hero {
    padding: 25px;
    border-radius: 20px;
    background: linear-gradient(
        135deg,
        #8b5cf6,
        #3b82f6
    );
    color: white;
}

</style>
""",
    unsafe_allow_html=True,
)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    selected = option_menu(
        menu_title="LeaveFlow",
        options=["Dashboard", "Apply Leave", "History", "Manager"],
        icons=["house", "calendar-plus", "clock-history", "people"],
        default_index=0,
    )

# ---------------- DASHBOARD ----------------

if selected == "Dashboard":

    st.markdown(
        """
    <div class="hero">
        <h1>🚀 Good Morning, Aswin</h1>
        <h3>Sales Department</h3>
        <p>Work hard. Rest smarter.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
        <div style="
            background: linear-gradient(135deg,#8b5cf6,#3b82f6);
            padding:25px;
            border-radius:20px;
            text-align:center;
            color:white;
        ">
            <h1>🏖️ 12</h1>
            <h4>Available Leaves</h4>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
        <div style="
            background: linear-gradient(135deg,#f59e0b,#ef4444);
            padding:25px;
            border-radius:20px;
            text-align:center;
            color:white;
        ">
            <h1>⏳ 2</h1>
            <h4>Pending Requests</h4>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
        <div style="
            background: linear-gradient(135deg,#10b981,#059669);
            padding:25px;
            border-radius:20px;
            text-align:center;
            color:white;
        ">
            <h1>✅ 5</h1>
            <h4>Approved Leaves</h4>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.write("")
    st.write("")

    st.write("")
    st.write("")

    st.subheader("📈 Recent Activity")

    st.markdown(
        """
    <div style="
        background:#1e293b;
        padding:20px;
        border-radius:15px;
        margin-bottom:10px;
    ">
        🟢 Sick Leave Approved
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
    <div style="
        background:#1e293b;
        padding:20px;
        border-radius:15px;
        margin-bottom:10px;
    ">
        🟡 Vacation Leave Pending
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
    <div style="
        background:#1e293b;
        padding:20px;
        border-radius:15px;
        margin-bottom:10px;
    ">
        🔴 Emergency Leave Rejected
    </div>
    """,
        unsafe_allow_html=True,
    )

# ---------------- APPLY LEAVE ----------------

elif selected == "Apply Leave":

    st.title("📝 New Leave Request")

    st.markdown(
        """
    <div style="
        background:#1e293b;
        padding:25px;
        border-radius:20px;
        margin-bottom:20px;
    ">
        <h3>Create a Leave Request</h3>
        <p>Fill the details below.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

    employee_id = st.number_input("Employee ID", min_value=1, value=2)

    leave_type = st.selectbox("Leave Type", ["Sick", "Casual", "Vacation", "Emergency"])

    start_date = st.date_input("Start Date")

    end_date = st.date_input("End Date")

    reason = st.text_area("Reason")

    if st.button("🚀 Submit Leave Request", use_container_width=True):

        payload = {
            "employee_id": employee_id,
            "leave_type": leave_type,
            "start_date": str(start_date),
            "end_date": str(end_date),
            "reason": reason,
        }

        response = requests.post(f"{API_URL}/leave/apply", json=payload)

        if response.status_code == 200:

            st.success("🎉 Leave Request Submitted Successfully!")

            st.json(response.json())

        else:

            st.error("Failed to submit request.")

# ---------------- HISTORY ----------------

elif selected == "History":

    st.title("📜 Leave History")

    employee_id = st.number_input(
        "Employee ID", min_value=1, value=2, key="history_emp"
    )

    if st.button("Load History", use_container_width=True):

        response = requests.get(f"{API_URL}/leave/history/{employee_id}")

        if response.status_code == 200:

            leaves = response.json()

            if len(leaves) == 0:
                st.warning("No leave history found.")

            else:

                for leave in leaves:

                    status = leave["status"]

                    with st.container():

                        st.markdown(f"### {leave['leave_type']} Leave")

                        st.info(f"""
📅 Start: {leave['start_date']}

📅 End: {leave['end_date']}

📝 Reason: {leave['reason']}
""")

                        if status == "Approved":
                            st.success("🟢 Approved")

                        elif status == "Rejected":
                            st.error("🔴 Rejected")

                        else:
                            st.warning("🟡 Pending")

                        st.divider()

        else:
            st.error("Failed to load history.")
# ---------------- MANAGER ----------------

elif selected == "Manager":

    st.title("👨‍💼 Manager Dashboard")

    all_response = requests.get(f"{API_URL}/leave/all")

    if all_response.status_code == 200:

        all_leaves = all_response.json()

        total = len(all_leaves)

        approved = len([leave for leave in all_leaves if leave["status"] == "Approved"])

        pending = len([leave for leave in all_leaves if leave["status"] == "Pending"])

        rejected = len([leave for leave in all_leaves if leave["status"] == "Rejected"])

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("📋 Total", total)
        col2.metric("🟢 Approved", approved)
        col3.metric("🟡 Pending", pending)
        col4.metric("🔴 Rejected", rejected)

        st.divider()

        response = requests.get(f"{API_URL}/leave/pending")

        if response.status_code == 200:

            leaves = response.json()

            if len(leaves) == 0:
                st.success("🎉 No pending leave requests!")

            else:
                for leave in leaves:

                    st.markdown(f"### 👤 Employee #{leave['employee_id']}")

                    st.info(f"""
    🏖 Leave Type: {leave['leave_type']}

    📅 Start: {leave['start_date']}

    📅 End: {leave['end_date']}

    📝 Reason: {leave['reason']}

    📌 Status: {leave['status']}
    """)

                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button(
                            f"✅ Approve #{leave['id']}", key=f"approve_{leave['id']}"
                        ):
                            response = requests.put(
                                f"{API_URL}/leave/approve/{leave['id']}"
                            )

                            if response.status_code == 200:
                                st.success("Approved!")
                                st.rerun()

                    with col2:
                        if st.button(
                            f"❌ Reject #{leave['id']}", key=f"reject_{leave['id']}"
                        ):
                            response = requests.put(f"{API_URL}/leave/reject/{leave['id']}")

                            if response.status_code == 200:
                                st.success("Rejected!")
                                st.rerun()
