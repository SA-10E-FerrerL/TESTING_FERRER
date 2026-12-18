# FOR INDEX 

from pyscript import document

def candidate_checker(e):
    club_members = ["Lara Ferrer", "Czyke Lizarda", "Marinette Dupain-Cheng", "Adrien Agreste", "Alya Césaire", "Nino Lahiffe", "Luka Couffaine","Katniss Everdeen", "Peeta Mellark", "Diana Akari", "Lea Johnson"]
    
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value # fron the html
    candidate_name = first_name + ' ' + last_name # concatenates everything together to make a full name
    checker = candidate_name.title() in club_members # asks if Charlie is in the club members in there
    messages = (f'Sorry {candidate_name}, your name is not on the list of club members.', f'Congratulations {candidate_name}, you are a member of the club!') #0 or 1
    document.getElementById("output").innerHTML = messages[checker] # displays the message in the result div tag

 # FOR ELEMENT CHECKER

# Diseases and their information stored in a dictionary!! 
diseases = {
    "Dengue": [
        "Dengue virus",
        "Transmitted through the bite of an infected Aedes mosquito",
        "High fever, headache, muscle pain, nausea, and rash"
    ],

    "Malaria": [
        "Plasmodium parasite",
        "Transmitted through the bite of an infected Anopheles mosquito",
        "Fever, chills, sweating, headache, and fatigue"
    ],

    "Tuberculosis": [
        "Mycobacterium tuberculosis bacteria",
        "Spread through the air when an infected person coughs or sneezes",
        "Persistent cough, chest pain, fever, night sweats, and weight loss"
    ],

    "Influenza": [
        "Influenza virus",
        "Spread through respiratory droplets and contact with contaminated surfaces",
        "Fever, cough, sore throat, body aches, and fatigue"
    ],

    "Measles": [
        "Measles virus",
        "Spread through the air and respiratory droplets",
        "Fever, cough, runny nose, red eyes, and skin rash"
    ],

    "Chickenpox": [
        "Varicella-zoster virus",
        "Spread through respiratory particles and direct contact with blister fluid",
        "Itchy rash, fever, tiredness, and loss of appetite"
    ],

    "Cholera": [
        "Vibrio cholerae bacteria",
        "Spread through food or water contaminated with the bacteria",
        "Watery diarrhea, vomiting, and dehydration"
    ],

    "COVID-19": [
        "SARS-CoV-2 virus",
        "Spread mainly through respiratory particles",
        "Fever, cough, sore throat, fatigue, and loss of taste or smell"
    ],

    "Rabies": [
        "Rabies virus",
        "Usually transmitted through the bite or scratch of an infected animal",
        "Fever, headache, weakness, and neurological symptoms"
    ],

    "Polio": [
        "Poliovirus",
        "Spread mainly through the fecal-oral route, often through contaminated food or water",
        "Fever, fatigue, headache, and muscle weakness"
    ]
}
# LOWKEY WANT TO ADD MORE DISEASES BUT I DONT WANNA OVERLOAD THE DICTIONARY LOL and it will be so much work to add more diseases and their information.... I will just leave it as is for now BUT BUT if you need like a full disease one, I'll be able to finish it in a month or year lol since there are many rare diseases...

# Checks whether the entered disease exists in the dictionary
def disease_checker(e):

    document.getElementById('result').innerHTML = " "

    disease1 = document.getElementById('disease_name').value.strip().title()

    result = diseases.get(
        disease1,
        ("Disease not found", "--", "--")
    )

    document.getElementById('result').innerHTML = f"""
    <b> Disease Name: </b> {disease1}<br>
    <b> Causative Agent: </b> {result[0]}<br>
    <b> Mode of Transmission: </b> {result[1]}<br>
    <b> Common Symptoms: </b> {result[2]}
    """

# FOR MEMBERS.HTML 

from js import document

# SCIENCE CLUB MEMBERS

# 1st - Grade 7 SET
grade7 = {
    "Lara Ferrer",
    "Czyke Lizarda",
    "Marinette Dupain-Cheng"
}

# 2nd - Grade 8 SET
grade8 = {
    "Adrien Agreste",
    "Alya Césaire",
    "Nino Lahiffe"
}

# 3rd - Grade 9 SET
grade9 = {
    "Luka Couffaine",
    "Katniss Everdeen",
    "Peeta Mellark"
}

# 4th - Grade 10 SET
grade10 = {
    "Diana Akari",
    "Lea Johnson"
}


# MASTER SET
# Combines all four grade sets using the union operator
master_set = grade7 | grade8 | grade9 | grade10


# DISPLAY ALL MEMBERS
def display_members():

    # Converts the master set into an HTML list
    members_html = "<br>".join(master_set)

    # Displays all members and the total count
    document.getElementById("output").innerHTML = f"""
        <h3>📋 Science Club Members</h3>

        <p class="member-list">
            {members_html}
        </p>

        <hr>

        <h4 class="total">
            👥 Total Number of Members: {len(master_set)}
        </h4>

        """ # I forgot to put the """ so I was struggling so bad  but what it does is that it allows me to write a multi-line string in Python. It is used to create a string that spans multiple lines, making it easier to format and read. In this case, it is used to create the HTML content that will be displayed on the webpage.

# Add a new member to the master set and update the display

def result_checker(event):

    # Gets the first name entered by the user
    first_name = document.getElementById("first_name").value.strip()

    # Gets the last name entered by the user
    last_name = document.getElementById("last_name").value.strip()

    # Combines the first and last names
    new_member = f"{first_name} {last_name}".strip()

    # Adds the new member to the master set
    master_set.add(new_member)

    # Updates the displayed member list
    display_members()

    # Clears the input boxes
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""


# INITIAL DISPLAY
display_members()
