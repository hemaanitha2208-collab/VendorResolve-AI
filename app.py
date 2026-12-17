import streamlit as st
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

st.set_page_config(
    page_title="VendorResolve AI",
    page_icon="📄",
    layout="wide"
)

st.title("📄 VendorResolve AI")
st.subheader("AI-powered Invoice Discrepancy Detection")

st.write(
    "Analyze vendor invoices, identify discrepancies "
    "and learn from previous vendor issues using Hindsight Memory."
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

    else:
        difference = round(
            abs(invoice_amount - purchase_order_amount), 2
        )

        client = None

        try:
            client = Hindsight(
                base_url=os.getenv("HINDSIGHT_BASE_URL"),
                api_key=os.getenv("HINDSIGHT_API_KEY")
            )

            st.header("Invoice Analysis")

            if difference == 0:
                st.success("No discrepancy detected.")
            else:
                st.error(f"Discrepancy detected: ₹{difference:,.2f}")

            st.write("Vendor:", vendor)
            st.write("Invoice Number:", invoice_number)

            # Recall previous vendor history
            st.subheader("Previous Vendor History")

            result = client.recall(
                bank_id="vendorresolve-ai",
                query=f"Previous invoice discrepancies and resolutions involving {vendor}"
            )

            if result.results:
                for memory in result.results:
                    st.info(memory.text)
            else:
                st.write("No previous vendor history found.")

            # Store current invoice details
            if difference > 0:
                memory_text = (
                    f"{vendor} submitted invoice number {invoice_number} "
                    f"for Rs. {invoice_amount} against a purchase order "
                    f"of Rs. {purchase_order_amount}. "
                    f"The discrepancy is Rs. {difference}. "
                    f"Human investigation is required."
                )
            else:
                memory_text = (
                    f"{vendor} submitted invoice number {invoice_number}. "
                    f"Invoice amount and purchase order amount match: "
                    f"Rs. {invoice_amount}."
                )

            client.retain(
                bank_id="vendorresolve-ai",
                content=memory_text
            )

            st.success("Invoice details saved to Hindsight Memory!")

            if difference > 0:
                st.warning(
                    "Suggested action: Review the invoice and purchase "
                    "order before approving payment."
                )

        except Exception as e:
            st.error(f"Hindsight error: {e}")

        finally:
            if client:
                client.close()

st.divider()
st.caption("VendorResolve AI | Built with Hindsight Memory")
