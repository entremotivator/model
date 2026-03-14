import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(page_title="Runway Fashion Show System", page_icon="👠", layout="wide")

st.title("👠 21 Day Fashion Show Production System")
st.caption("Complete Fashion Show Planning Platform")

# -------------------------------------------------
# SESSION STATE STORAGE
# -------------------------------------------------

def init_state():
    if "event_date" not in st.session_state:
        st.session_state.event_date = datetime.now() + timedelta(days=21)

    if "models" not in st.session_state:
        st.session_state.models = []

    if "designers" not in st.session_state:
        st.session_state.designers = []

    if "outfits" not in st.session_state:
        st.session_state.outfits = []

    if "tickets" not in st.session_state:
        st.session_state.tickets = []

    if "sponsors" not in st.session_state:
        st.session_state.sponsors = []

init_state()

# -------------------------------------------------
# SIDEBAR NAVIGATION
# -------------------------------------------------

st.sidebar.title("Fashion Show Control")

page = st.sidebar.radio(
    "Platform Modules",
    [
        "Runway Countdown",
        "Command Center",
        "Model Casting",
        "Designer Manager",
        "Outfit Library",
        "Ticket Sales",
        "Sponsors",
        "Runway Schedule",
        "Rehearsal Tracker",
        "Event Settings"
    ]
)

# -------------------------------------------------
# RUNWAY COUNTDOWN
# -------------------------------------------------

if page == "Runway Countdown":

    st.header("⏳ Runway Countdown")

    now = datetime.now()
    event_date = st.session_state.event_date
    remaining = event_date - now

    days = remaining.days
    hours = remaining.seconds // 3600
    minutes = (remaining.seconds % 3600) // 60
    seconds = remaining.seconds % 60

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Days", days)
    col2.metric("Hours", hours)
    col3.metric("Minutes", minutes)
    col4.metric("Seconds", seconds)

    progress = (21 - days) / 21
    progress = max(0, min(progress, 1))

    st.progress(progress)

    st.write(f"Runway preparation completion: **{int(progress*100)}%**")

    preparation = [
        "Concept Development",
        "Theme Selection",
        "Designer Invitations",
        "Model Casting",
        "Fabric Selection",
        "Lookbook Production",
        "Accessory Design",
        "Hair and Makeup Concepts",
        "Stage Planning",
        "Lighting Setup",
        "Music Selection",
        "Marketing Campaign",
        "Press Outreach",
        "Social Media Teasers",
        "Model Fittings",
        "Outfit Adjustments",
        "Runway Walk Training",
        "Technical Rehearsal",
        "Final Fittings",
        "Dress Rehearsal",
        "SHOW DAY"
    ]

    day_index = min(max(0,21-days),20)

    st.info(f"Today's Production Focus: **{preparation[day_index]}**")

    if remaining.total_seconds() <= 0:
        st.success("🎉 Fashion Show Begins!")
        st.balloons()

# -------------------------------------------------
# COMMAND CENTER
# -------------------------------------------------

elif page == "Command Center":

    st.header("📊 Fashion Show Command Center")

    col1,col2,col3,col4,col5 = st.columns(5)

    col1.metric("Models", len(st.session_state.models))
    col2.metric("Designers", len(st.session_state.designers))
    col3.metric("Outfits", len(st.session_state.outfits))
    col4.metric("Tickets", len(st.session_state.tickets))
    col5.metric("Sponsors", len(st.session_state.sponsors))

    st.markdown("---")

    st.subheader("Event Overview")

    location = st.text_input("Event Location","Grand Runway Hall")
    theme = st.text_input("Fashion Theme","Future Couture")
    audience = st.number_input("Expected Audience",100,10000,500)

    st.success(f"{theme} | {location} | Audience Capacity: {audience}")

# -------------------------------------------------
# MODEL CASTING
# -------------------------------------------------

elif page == "Model Casting":

    st.header("🧍 Model Casting")

    with st.form("model_form"):

        name = st.text_input("Model Name")
        height = st.number_input("Height (cm)",150,220)
        category = st.selectbox(
            "Runway Category",
            ["High Fashion","Streetwear","Luxury","Avant Garde"]
        )

        submit = st.form_submit_button("Add Model")

        if submit:
            st.session_state.models.append({
                "Name":name,
                "Height":height,
                "Category":category
            })

    if st.session_state.models:
        df = pd.DataFrame(st.session_state.models)
        st.dataframe(df,use_container_width=True)

# -------------------------------------------------
# DESIGNERS
# -------------------------------------------------

elif page == "Designer Manager":

    st.header("🧵 Designer Manager")

    with st.form("designer_form"):

        name = st.text_input("Designer Name")
        brand = st.text_input("Brand")
        collection = st.text_input("Collection Name")

        submit = st.form_submit_button("Add Designer")

        if submit:
            st.session_state.designers.append({
                "Designer":name,
                "Brand":brand,
                "Collection":collection
            })

    if st.session_state.designers:
        df = pd.DataFrame(st.session_state.designers)
        st.dataframe(df,use_container_width=True)

# -------------------------------------------------
# OUTFIT LIBRARY
# -------------------------------------------------

elif page == "Outfit Library":

    st.header("👗 Outfit Library")

    image = st.file_uploader("Upload Outfit Image",type=["png","jpg","jpeg"])

    outfit_name = st.text_input("Outfit Name")
    designer = st.text_input("Designer")

    if st.button("Save Outfit"):

        st.session_state.outfits.append({
            "Outfit":outfit_name,
            "Designer":designer
        })

        st.success("Outfit Saved")

    if st.session_state.outfits:
        df = pd.DataFrame(st.session_state.outfits)
        st.dataframe(df,use_container_width=True)

# -------------------------------------------------
# TICKET SALES
# -------------------------------------------------

elif page == "Ticket Sales":

    st.header("🎟 Ticket Sales")

    ticket_prices = {
        "VIP Front Row":250,
        "Premium":150,
        "General":75
    }

    with st.form("ticket_form"):

        name = st.text_input("Customer Name")
        ticket = st.selectbox("Ticket Type",list(ticket_prices.keys()))
        price = ticket_prices[ticket]

        st.write(f"Ticket Price: ${price}")

        submit = st.form_submit_button("Purchase")

        if submit:

            st.session_state.tickets.append({
                "Customer":name,
                "Ticket":ticket,
                "Price":price
            })

    if st.session_state.tickets:

        df = pd.DataFrame(st.session_state.tickets)

        st.dataframe(df,use_container_width=True)

        revenue = df["Price"].sum()

        st.metric("Total Revenue",f"${revenue}")

# -------------------------------------------------
# SPONSORS
# -------------------------------------------------

elif page == "Sponsors":

    st.header("💎 Sponsor Manager")

    with st.form("sponsor_form"):

        company = st.text_input("Sponsor Company")
        tier = st.selectbox(
            "Sponsor Tier",
            ["Platinum","Gold","Silver","Bronze"]
        )

        submit = st.form_submit_button("Add Sponsor")

        if submit:

            st.session_state.sponsors.append({
                "Company":company,
                "Tier":tier
            })

    if st.session_state.sponsors:

        df = pd.DataFrame(st.session_state.sponsors)
        st.dataframe(df,use_container_width=True)

# -------------------------------------------------
# RUNWAY SCHEDULE
# -------------------------------------------------

elif page == "Runway Schedule":

    st.header("📅 Runway Schedule")

    schedule = pd.DataFrame({
        "Time":[
            "6:00 PM",
            "6:30 PM",
            "7:00 PM",
            "7:30 PM",
            "8:00 PM",
            "8:30 PM"
        ],
        "Segment":[
            "Doors Open",
            "Opening Designer",
            "Streetwear Collection",
            "Luxury Collection",
            "Avant Garde Showcase",
            "Grand Finale"
        ]
    })

    st.table(schedule)

# -------------------------------------------------
# REHEARSAL TRACKER
# -------------------------------------------------

elif page == "Rehearsal Tracker":

    st.header("🎭 Runway Rehearsal Tracker")

    checklist = [
        "Lighting Setup",
        "Sound System Test",
        "Model Walk Practice",
        "Outfit Change Timing",
        "Camera Positions",
        "Final Dress Rehearsal"
    ]

    for item in checklist:
        st.checkbox(item)

# -------------------------------------------------
# EVENT SETTINGS
# -------------------------------------------------

elif page == "Event Settings":

    st.header("⚙ Event Settings")

    date = st.date_input("Event Date")

    if st.button("Update Event Date"):
        st.session_state.event_date = datetime.combine(date, datetime.min.time())
        st.success("Event Date Updated")

st.markdown("---")
st.caption("Runway Fashion Production Platform")
