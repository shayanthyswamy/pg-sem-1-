from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)


# ---------------- MYSQL CONNECTION ----------------

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shayuu@123",
    database="TouristPlanner"
)

cursor = db.cursor()


# ---------------- HOME PAGE ----------------

@app.route('/')
def home():
    return render_template('index.html')


# ---------------- GENERATE ITINERARY ----------------

@app.route('/plan', methods=['POST'])
def plan():

    name = request.form['name']
    destination = request.form['destination']
    days = int(request.form['days'])
    budget = request.form['budget']
    transport = request.form['transport']
    hotel = request.form['hotel']
    interests = request.form['interests']


    # -------- STORE DATA INTO MYSQL --------

    # Insert Tourist

    cursor.execute(
        "INSERT INTO Tourist(Name, Budget) VALUES (%s, %s)",
        (name, budget)
    )

    tourist_id = cursor.lastrowid


    # Insert Destination

    cursor.execute(
        "INSERT INTO Destination(PlaceName) VALUES (%s)",
        (destination,)
    )

    destination_id = cursor.lastrowid


    # Insert Hotel

    cursor.execute(
        "INSERT INTO Hotel(HotelType) VALUES (%s)",
        (hotel,)
    )

    hotel_id = cursor.lastrowid


    # Insert Itinerary using Foreign Keys

    
    cursor.execute(
    """
    INSERT INTO Itinerary
    (TouristID, DestinationID, HotelID, Budget, Days, Transport, Interests)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        tourist_id,
        destination_id,
        hotel_id,
        budget,
        days,
        transport,
        interests
    )
)
    db.commit()


    # -------- 20 DAY ITINERARY DATA --------

    places = {

        "Mysore": [
            "Visit Mysore Palace and Devaraja Market",
            "Explore Chamundi Hills and St. Philomena's Church",
            "Enjoy Mysore Zoo and Brindavan Gardens",
            "Taste famous Mysore Masala Dosa and Mysore Pak",
            "Visit Karanji Lake and Butterfly Park",
            "Explore Jaganmohan Palace Art Gallery",
            "Enjoy boating at Kukkarahalli Lake",
            "Visit Ranganathittu Bird Sanctuary",
            "Take a heritage walk around Mysore city",
            "Shop for sandalwood products and silk sarees",
            "Visit Mysore Rail Museum",
            "Explore Melody World Wax Museum",
            "Spend time at Lingabudi Lake and nature park",
            "Visit Sri Chamarajendra Zoological Gardens in detail",
            "Enjoy traditional Karnataka cuisine at local restaurants",
            "Visit Lalitha Mahal Palace and gardens",
            "Explore Srirangapatna Fort and historical sites",
            "Visit Tipu Sultan's Summer Palace and Gumbaz",
            "Enjoy the musical fountain show at Brindavan Gardens",
            "Relax with a Mysore cultural music and dance evening"
        ],


        "Coorg": [
            "Visit Abbey Falls and Raja's Seat",
            "Explore Dubare Elephant Camp",
            "Enjoy a coffee plantation tour",
            "Relax at Mandalpatti View Point",
            "Visit Talacauvery and Bhagamandala Temple",
            "Take a nature walk through Coorg forests",
            "Enjoy river rafting in the Barapole River",
            "Visit Nisargadhama island and hanging bridge",
            "Explore Omkareshwara Temple",
            "Taste authentic Coorgi cuisine",
            "Visit Iruppu Falls and surrounding forest area",
            "Enjoy bird watching at Pushpagiri Wildlife Sanctuary",
            "Take scenic photographs at Madikeri Fort",
            "Visit Chiklihole Reservoir during sunset",
            "Enjoy a jeep ride to offbeat viewpoints",
            "Explore local spice gardens",
            "Visit Harangi Dam",
            "Spend time camping under the Coorg night sky",
            "Enjoy trekking around Tadiandamol Peak",
            "Relax at a hillside homestay"
        ],
                "Ooty": [
            "Visit Ooty Lake and enjoy boating",
            "Explore the Government Botanical Garden",
            "Ride the Nilgiri Mountain Railway",
            "Visit Doddabetta Peak for panoramic views",
            "Enjoy shopping for homemade chocolates and tea",
            "Visit Rose Garden and flower exhibitions",
            "Explore Emerald Lake and Avalanche Lake",
            "Enjoy a picnic at Pykara Falls and Pykara Lake",
            "Take a tea factory tour and tea tasting session",
            "Visit Thread Garden and Wax World Museum",
            "Explore the tranquil surroundings of Upper Bhavani",
            "Enjoy horseback riding near Ooty Lake",
            "Visit Stone House and learn Ooty's colonial history",
            "Take a scenic drive through Coonoor tea estates",
            "Visit Sim's Park and Dolphin's Nose viewpoint",
            "Enjoy photography at Catherine Falls",
            "Relax with a bonfire evening at a hill resort",
            "Explore local markets for eucalyptus oils and handicrafts",
            "Enjoy a sunrise view from Doddabetta hills",
            "Spend a peaceful evening overlooking the Nilgiri mountains"
        ],


        "Goa": [
            "Relax at Baga Beach and Calangute Beach",
            "Visit Fort Aguada and enjoy sunset views",
            "Explore Chapora Fort and Vagator Beach",
            "Enjoy water sports such as parasailing and jet skiing",
            "Visit Basilica of Bom Jesus and Se Cathedral",
            "Explore the colorful streets of Panjim and Fontainhas",
            "Enjoy authentic Goan seafood and beach shacks",
            "Take a Mandovi River sunset cruise",
            "Visit Anjuna Flea Market and local handicraft stalls",
            "Relax at Palolem Beach and enjoy kayaking",
            "Explore Dudhsagar Waterfalls and surrounding forest",
            "Visit Dona Paula viewpoint and Miramar Beach",
            "Enjoy a spice plantation tour with traditional lunch",
            "Explore Old Goa churches and Portuguese architecture",
            "Spend an evening at Candolim Beach cafes and live music spots",
            "Visit Butterfly Beach by boat and enjoy the shoreline",
            "Enjoy snorkeling and dolphin watching tours",
            "Explore local Goan bakeries and traditional desserts",
            "Take a bicycle ride through South Goa villages",
            "Relax with a beachside cultural and music evening"
        ]
    }


    # -------- GENERATE DAY-WISE PLAN --------

    itinerary = []

    selected_places = places.get(
        destination,
        ["Explore local attractions"]
    )


    for i in range(days):
        activity = selected_places[i % len(selected_places)]
        itinerary.append(
            f"Day {i+1}: {activity}."
        )


    return render_template(
        'result.html',
        name=name,
        destination=destination,
        days=days,
        budget=budget,
        transport=transport,
        hotel=hotel,
        interests=interests,
        itinerary=itinerary
    )


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)