import streamlit as st

st.set_page_config(
    page_title="VendorResolve AI",
    page_icon="📄",
    layout="wide"
)

st.title("📄 VendorResolve AI")
st.subheader("AI-powered Invoice Discrepancy Detection")

st.write(
    "Analyze vendor invoices, identify discrepancies "
    "and learn from previous vendor issues."
)

st.divider()

st.header("Enter Invoice Details")

vendor = st.text_input("Vendor Name")
invoice_number = st.text_input("Invoice Number")
invoice_amount = st.number_input(
    "Invoice Amount (₹)", min_value=0.0
)
purchase_order_amount = st.number_input(
    "Purchase Order Amount (₹)", min_value=0.0
)

if st.button("Analyze Invoice"):
    if not vendor or not invoice_number:
        st.warning("Please enter vendor name and invoice number.")
    elif invoice_amount == purchase_order_amount:
        st.success("No discrepancy detected.")
    else:
        difference = abs(invoice_amount - purchase_order_amount)
        st.error(f"Discrepancy detected: ₹{difference:,.2f}")
        st.write("Vendor:", vendor)
        st.write("Invoice:", invoice_number)
        st.info("Further investigation is required.")

st.divider()
st.caption("VendorResolve AI | Built with Hindsight Memory")
