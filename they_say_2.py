import streamlit as st
from bs4 import BeautifulSoup
import requests

# Configure page
st.set_page_config(
    page_title="Laptop Collection",
    page_icon="💻",
    layout="wide"
)

# Title
st.title("💻 Laptop Collection")
st.markdown("---")

# Scrape data
@st.cache_data
def scrape_laptops():
    url = 'https://www.technolife.com/category/laptop-equipment/laptop'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    descriptions = soup.select('section.relative.w-full h2')
    prices = soup.select('section.relative.w-full p.text-primary-shade-1')
    images = soup.select('section.relative.w-full img')
    
    laptops = []
    for i, (desc, price, img) in enumerate(zip(descriptions, prices, images)):
        img_url = 'https://www.technolife.com' + img.get('src')
        laptops.append({
            'id': i,
            'name': desc.get_text().strip(),
            'price': price.get_text().strip(),
            'img_url': img_url
        })
    return laptops

# Load laptops
laptops = scrape_laptops()

# Sidebar filters
st.sidebar.header("🔍 Filters")
view_mode = st.sidebar.radio("View Mode", ["Grid View", "List View"])
st.sidebar.info(f"📊 Total Laptops: {len(laptops)}")

# Search
search = st.sidebar.text_input("🔎 Search")
if search:
    laptops = [l for l in laptops if search.lower() in l['name'].lower()]

# Display laptops
if view_mode == "Grid View":
    cols = st.columns(3)
    for idx, laptop in enumerate(laptops):
        with cols[idx % 3]:
            with st.container():
                st.image(laptop['img_url'], use_container_width=True)
                st.subheader(laptop['name'])
                st.markdown(f"**Price:** {laptop['price']}")
                st.button("View Details", key=f"btn_{laptop['id']}")
                st.markdown("---")
else:  # List View
    for laptop in laptops:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(laptop['img_url'], use_container_width=True)
        with col2:
            st.header(laptop['name'])
            st.markdown(f"**Price:** {laptop['price']}")
            st.button("View Details", key=f"btn_{laptop['id']}")
        st.markdown("---")