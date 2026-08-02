import streamlit as st

st.set_page_config(page_title="Common git commands", layout="wide")
st.title("Common git commands")
st.header("Setup")

st.write('Set the name and email attached to your commits and tags.')
st.code('''
git config --global user.name 'Your name'
git config --global user.email 'Your email'
''')

st.sidebar.title('ToC')
st.sidebar.header('Setup')
st.sidebar.header('Starting a Project with Git')
st.sidebar.header('Make a Change')
st.sidebar.header('Basic Git Concepts')
st.sidebar.header('Branches')
st.sidebar.header('Merging')
st.sidebar.header('Ignoring Patterns')
st.sidebar.header('Undoing Things')
st.sidebar.header('Review your Repo')
st.sidebar.header('Synchronizing / Updating')
