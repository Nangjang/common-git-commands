import streamlit as st

st.set_page_config(page_title="Common git commands", layout="wide")
st.title("Common git commands")
st.header("Setup")

st.write('Set the name and email attached to your commits and tags.')
st.code('''
git config --global user.name 'Your name'
git config --global user.email 'Your email'
''')

