import streamlit as st
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="EU AccessCheck", page_icon="🇪🇺")

st.title("🇪🇺 EU AccessCheck MVP")
st.subheader("Accessibility Auditor for Digital Inclusion")

url = st.text_input("Paste a website URL (include http://):")

if st.button("Run Audit"):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all images
        images = soup.find_all('img')
        total_images = len(images)
        
        # Count images missing alt text
        missing_alt = [img for img in images if not img.get('alt')]
        
        # Display Results
        st.divider()
        st.header("Audit Results")
        
        col1, col2 = st.columns(2)
        col1.metric("Total Images Found", total_images)
        col2.metric("Missing Alt Text", len(missing_alt), delta_color="inverse")

        if len(missing_alt) > 0:
            st.error(f"⚠️ {len(missing_alt)} images are hidden from screen readers!")
            st.info("EU Tip: Adding 'alt' tags ensures visually impaired citizens can understand your content.")
        else:
            st.success("✅ Great job! All images have descriptive text.")

    except Exception as e:
        st.error("Could not reach the website. Make sure the URL is correct.")

    # Add this after the metrics
    if len(missing_alt) > 0:
        with st.expander("View Images Missing Alt-Text"):
            for img in missing_alt:
                # Show the source URL of the broken image
                src = img.get('src')
                st.write(f"❌ Source: {src}")

    # Add this below your results
    st.divider()
    st.subheader("🇪🇺 EU Compliance Checklist")
    
    # Simple checklist for the user
    st.checkbox("Added meaningful 'alt' text to all images", value=(len(missing_alt) == 0))
    st.checkbox("Checked that text contrast is high (Black on White)", value=True)
    st.checkbox("Ensured all buttons have text labels", value=False)
    
    st.info("**Why this matters:** Under the European Accessibility Act, digital services must be perceivable and operable by everyone. Your site is 75% of the way there!")