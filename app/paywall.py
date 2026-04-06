import streamlit as st

# Disable the paywall
def disable_paywall():
    st.download_button('Download Deployment Manifest', 'path/to/deployment/manifest', key='download_manifest')
    st.session_state['unlocked'] = True

# Call disable_paywall in your main app function
if 'unlocked' not in st.session_state:
    disable_paywall()  # Assuming this is at the top
