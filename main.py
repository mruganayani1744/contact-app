# #import requests
# import streamlit as st
# import pandas as pd

# #for user in users:
#    # print(user['id'],user['name'],user['email'])
#     #print("====================================")


# st.set_page_config(
#     page_title="Contact App",
#     page_icon="☎️"
# )

# st.title("Contact App")

# st.write("Click on the button to fetch user's data")

# if st.button("Fetch Contacts"):
#     st.write("Button clicked!")
#     response = requests.get("https://jsonplaceholder.typicode.com/users")
#     users=response.json()


# users_data=[]
# for user in users:
#     users_data.append({
#         "ID": user['id'],
#         "Name": user['name'],
#         "Email": user['email'],
#         "website": user['website']
#     })


# df=pd.DataFrame(users_data)

# st.subheader("Contacts information")
# st.dataframe(df)

import requests
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Contact App",
    page_icon="☎️"
)

st.title("Contact App")

st.write("Click on the button to fetch user's data")

if st.button("Fetch Contacts"):
    st.write("Button clicked!")
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    users = response.json()

    users_data = []

    for user in users:
        users_data.append({
            "ID": user['id'],
            "Name": user['name'],
            "Email": user['email'],
            "Website": user['website']
        })

    df = pd.DataFrame(users_data)

    st.subheader("Contacts Information")
    st.dataframe(df)