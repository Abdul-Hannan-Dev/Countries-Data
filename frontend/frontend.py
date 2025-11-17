import streamlit as st
import requests,json
from backend.backend import selected_country
from backend.database import insert_country_data,create_table,display_data
st.sidebar.subheader('Choose:')
if "page" not in st.session_state:
    st.session_state.page = "home."

def set_page(page_name):
    st.session_state.page = page_name
st.sidebar.button("Home.", on_click=lambda: set_page("home."))
st.sidebar.button("Info about a country.", on_click=lambda: set_page("Info about a country."))
st.sidebar.button("Compare Countries.", on_click=lambda: set_page("Compare Countries."))


if st.session_state.page == "home.":
    st.header("Welcome to Countries Data App")
    res = requests.get("http://127.0.0.1:8000/")
    st.subheader('Info:')
    st.text('In this app, you can get information about a country')
elif st.session_state.page == "Info about a country.":
    st.title("Country Data")
    data=requests.get("http://127.0.0.1:8000/countries_data").json()
    data_list=[]
    for index,i in enumerate(data):
        data_list.append(data[index][0])
    selected_cont=st.selectbox('select a country',data_list)
    data=selected_country(selected_cont)
    for index,i in enumerate(data):
        if data[index]["name"]["common"].lower()==selected_cont.lower():
            country=data[index]
    create_table()
    st.subheader("Country's Details:")
    official_name = country["name"]["official"]
    common_name = country["name"]["common"]
    currencies = ", ".join(
        [f"{info['name']} ({code})" for code, info in country["currencies"].items()]
    )
    capital = ", ".join(country["capital"])
    demonym_f = country["demonyms"]["eng"]["f"]
    demonym_m = country["demonyms"]["eng"]["m"]
    border_names = []
    for code in country.get("borders", []):
        border_resp = requests.get(f"https://restcountries.com/v3.1/alpha/{code}")
        if border_resp.status_code == 200:
            border_data = border_resp.json()
            border_names.append(border_data[0]["name"]["common"])
    borders = ", ".join(border_names) if border_names else "None"
    un_member = "Yes" if country["unMember"] else "No"
    continent = ", ".join(country["continents"])
    population = f"{country['population']:,}"
    gini_score = list(country["gini"].values())[0] if "gini" in country else "N/A"
    languages = ", ".join(country["languages"].values())
    flag_url = country["flags"]["png"]
    insert_country_data(official_name,common_name,currencies,capital,demonym_f,demonym_m,
                        borders,un_member,continent,population,gini_score,languages,flag_url)
    info = {
        "Official Name": official_name,
        "Common Name": common_name,
        "Currencies": currencies,
        "Capital": capital,
        "Demonym (F)": demonym_f,
        "Demonym (M)": demonym_m,
        "Border Countries": borders,
        "UN Member": un_member,
        "Continent": continent,
        "Population": population,
        "Gini": gini_score,
        "Languages": languages,
    }
    st.image(flag_url)
    for key, value in info.items():
        st.text(f"{key}: {value}")
    data = display_data()
    json_data = json.dumps(data[-1], indent=4)
    st.download_button(
        label=f"Download {selected_cont}'s data JSON",
        data=json_data,
        file_name=f"{selected_cont}'s_data.json",
        mime="application/json"
    )
elif st.session_state.page == "Compare Countries.":
    data = requests.get("http://127.0.0.1:8000/countries_data").json()
    data_list = []

    for i in data:
        data_list.append(i[0])

    if "sel" not in st.session_state:
        st.session_state.sel = []

    sel = st.multiselect("Select max 4:", data_list, default=st.session_state.sel)

    if len(sel) > 4:
        st.error("You can select only 4 items! Data of only the first 4 will be shown")
    else:
        st.session_state.sel = sel


    if len(st.session_state.sel) > 0:
        cols = st.columns(len(st.session_state.sel))
        create_table()
        for idx, country in enumerate(st.session_state.sel):
            with cols[idx]:
                st.subheader(country)
                selected_country(country)
                data=requests.get("http://127.0.0.1:8000/countries_data").json()
                data_list=[]
                for index,i in enumerate(data):
                    data_list.append(data[index][0])
                data=selected_country(country)
                for index,i in enumerate(data):
                    if data[index]["name"]["common"].lower()==country.lower():
                        country=data[index]
                create_table()
                official_name = country["name"]["official"]
                common_name = country["name"]["common"]
                currencies = ", ".join(
                    [f"{info['name']} ({code})" for code, info in country["currencies"].items()]
                )
                capital = ", ".join(country["capital"])
                demonym_f = country["demonyms"]["eng"]["f"]
                demonym_m = country["demonyms"]["eng"]["m"]
                border_names = []
                for code in country.get("borders", []):
                    border_resp = requests.get(f"https://restcountries.com/v3.1/alpha/{code}")
                    if border_resp.status_code == 200:
                        border_data = border_resp.json()
                        border_names.append(border_data[0]["name"]["common"])
                borders = ", ".join(border_names) if border_names else "None"
                un_member = "Yes" if country["unMember"] else "No"
                continent = ", ".join(country["continents"])
                population = f"{country['population']:,}"
                gini_score = list(country["gini"].values())[0] if "gini" in country else "N/A"
                languages = ", ".join(country["languages"].values())
                flag_url = country["flags"]["png"]
                insert_country_data(official_name,common_name,currencies,capital,demonym_f,demonym_m,
                                    borders,un_member,continent,population,gini_score,languages,flag_url)
                info = {
                    "Official Name": official_name,
                    "Common Name": common_name,
                    "Currencies": currencies,
                    "Capital": capital,
                    "Demonym (F)": demonym_f,
                    "Demonym (M)": demonym_m,
                    "Border Countries": borders,
                    "UN Member": un_member,
                    "Continent": continent,
                    "Population": population,
                    "Gini": gini_score,
                    "Languages": languages,
                }
                st.image(flag_url)
                for key, value in info.items():
                    st.text(f"{key}: {value}")
                data = display_data()
