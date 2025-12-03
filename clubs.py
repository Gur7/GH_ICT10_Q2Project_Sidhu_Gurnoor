from js import document
from pyodide.ffi import create_proxy

club_data = {
    "Basketball Varsity": {
        "Name": "Basketball Varsity",
        "Description": "The basketball team focuses on skills, teamwork, and competitions.",
        "Meeting Time": "Mon 3:00 PM to 5:00 PM",
        "Location": "Quadrangle",
        "Moderator": "Bjorn Joshua G. Amargo",
        "Number of Members": 25,
        "Category": "Sports"
    },
    "Volleyball Varsity": {
        "Name": "Volleyball Varsity",
        "Description": "Trains for tournaments and develops competitive strategies.",
        "Meeting Time": "Tue / Fri 3:00 PM to 5:00 PM",
        "Location": "Quadrangle",
        "Moderator": "Mark Vincent Hervacio",
        "Number of Members": 25,
        "Category": "Sports"
    },
    "Monarch (Dance Club)": {
        "Name": "Monarch (Dance Club)",
        "Description": "Dance troupe performing hip-hop, contemporary, and cultural dances.",
        "Meeting Time": "Wed / Fri 3:00 PM to 5:00 PM",
        "Location": "Dance Room or Maria Montessori Hall",
        "Moderator": "Akihiro Marutani",
        "Number of Members": 20,
        "Category": "Dance"
    }
}

def show_club(name):
    info = club_data[name]

    formatted = (
        f"Name: {info['Name']}\n"
        f"Description: {info['Description']}\n"
        f"Meeting Time: {info['Meeting Time']}\n"
        f"Location: {info['Location']}\n"
        f"Moderator: {info['Moderator']}\n"
        f"Number of Members: {info['Number of Members']}\n"
        f"Category: {info['Category']}"
    )

    document.getElementById("output").textContent = formatted


# Create buttons
button_container = document.getElementById("button-container")

for club_name in club_data:
    btn = document.createElement("button")
    btn.innerText = club_name
    proxy = create_proxy(lambda e, name=club_name: show_club(name))
    btn.addEventListener("click", proxy)
    button_container.appendChild(btn)