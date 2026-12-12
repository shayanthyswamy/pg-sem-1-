/**
 * SmartTrip – Itinerary Engine (mirrors GenerateItineraryServlet logic)
 */

const ATTRACTIONS = {
    'Mysore-Nature': ['Chamundi Hills', 'Brindavan Gardens', 'KRS Dam', 'Karighatta Viewpoint'],
    'Mysore-Food': ['Devaraja Market food walk', 'Mysore street food tour', 'Mylari Dosa breakfast'],
    'Mysore-Adventure': ['Chamundi Hills trek', 'Boating at KRS Dam', 'Cycling around Mysore Palace'],
    'Mysore-Shopping': ['Devaraja Market', 'Mysore silk shopping', 'Sandalwood crafts at Cauvery Emporium'],
    'Mysore-Culture': ['Mysore Palace', "St. Philomena's Church", 'Mysore Zoo', 'Jaganmohan Palace'],

    'Goa-Nature': ['Dudhsagar Falls', 'Spice Plantation tour', 'Salim Ali Bird Sanctuary'],
    'Goa-Food': ['Beach shack seafood dinner', 'Fontainhas Portuguese food walk', 'Goan fish thali lunch'],
    'Goa-Adventure': ['Water sports at Baga Beach', 'Scuba diving at Grande Island', 'Parasailing at Calangute'],
    'Goa-Shopping': ['Anjuna Flea Market', 'Mapusa Market', 'Beachside souvenir stalls'],
    'Goa-Culture': ['Basilica of Bom Jesus', 'Fort Aguada', 'Old Goa churches tour', 'Fontainhas heritage walk'],

    'Jaipur-Nature': ['Nahargarh sunset point', 'Jhalana Leopard Safari', 'Sisodia Rani Garden'],
    'Jaipur-Food': ['Lassiwala on MI Road', 'Dal Baati Churma at Chokhi Dhani', 'Old city street food'],
    'Jaipur-Adventure': ['Hot air balloon ride', 'Elephant ride at Amber Fort', 'ATV at Nahargarh'],
    'Jaipur-Shopping': ['Johari Bazaar jewelry', 'Bapu Bazaar textiles', 'Tripolia Bazaar handicrafts'],
    'Jaipur-Culture': ['Amber Fort', 'Hawa Mahal', 'City Palace', 'Jantar Mantar'],

    'Ooty-Nature': ['Botanical Gardens', 'Doddabetta Peak', 'Pykara Lake & Falls', 'Emerald Lake'],
    'Ooty-Food': ['Homemade chocolates at Main Bazaar', 'Tea estate tasting', 'Local bakery treats'],
    'Ooty-Adventure': ['Nilgiri Mountain Railway', 'Trekking at Mukurthi', 'Boating at Pykara Lake'],
    'Ooty-Shopping': ['Tea & spice shopping', 'Handmade chocolates', 'Toda tribal crafts'],
    'Ooty-Culture': ["Rose Garden", "St. Stephen's Church", 'Wax World Museum', 'Thread Garden'],

    'Delhi-Nature': ['Lodhi Garden morning walk', 'Garden of Five Senses', 'Yamuna Biodiversity Park'],
    'Delhi-Food': ['Paranthe Wali Gali', "Karim's Old Delhi", 'Connaught Place food crawl'],
    'Delhi-Adventure': ['Qutub Minar climb', 'Cycle tour of Old Delhi', 'Hot air balloon at Damdama'],
    'Delhi-Shopping': ['Chandni Chowk bazaar', 'Dilli Haat crafts', 'Sarojini Nagar market'],
    'Delhi-Culture': ['Red Fort', 'India Gate', "Humayun's Tomb", 'Qutub Minar', 'Lotus Temple']
};

const HOTELS = {
    Mysore: 'Hotel Pai Vista / Radisson Blu (₹800–2000/night)',
    Goa: 'Taj Holiday Village / Calangute beach resorts (₹1500–3500/night)',
    Jaipur: 'ITC Rajputana / Heritage havelis (₹1200–2800/night)',
    Ooty: 'Savoy Ooty / Sterling Fern Hill (₹1500–3000/night)',
    Delhi: 'The Lalit / Hotel Bloomrooms (₹1000–2500/night)'
};

function collectPlaces(destination, interests) {
    const places = new Set();

    interests.forEach(interest => {
        const key = `${destination}-${interest}`;
        if (ATTRACTIONS[key]) {
            ATTRACTIONS[key].forEach(p => places.add(p));
        }
    });

    if (places.size === 0) {
        Object.keys(ATTRACTIONS)
            .filter(k => k.startsWith(`${destination}-`))
            .forEach(k => ATTRACTIONS[k].forEach(p => places.add(p)));
    }

    if (places.size === 0) {
        return ['Local sightseeing tour', 'Popular market visit', 'Heritage walk', 'Evening leisure time'];
    }

    return Array.from(places);
}

function distributeAcrossDays(places, days) {
    const dayPlans = [];
    let index = 0;
    const perDay = Math.max(2, Math.ceil(places.length / days));

    for (let d = 1; d <= days; d++) {
        const dayPlaces = [];
        for (let i = 0; i < perDay && index < places.length; i++) {
            dayPlaces.push(places[index++]);
        }
        if (dayPlaces.length === 0) {
            dayPlaces.push(d === days ? 'Shopping and return journey' : 'Free exploration & local cafes');
        }
        dayPlans.push({ day: d, places: dayPlaces });
    }

    return dayPlans;
}

function estimateCosts(destination, days, budget) {
    const hotelRates = { Goa: 1800, Jaipur: 1500, Ooty: 1600, Delhi: 1400 };
    const hotelPerDay = hotelRates[destination] || 1200;

    let hotel = hotelPerDay * Math.max(1, days - 1);
    let food = 400 * days;
    let transport = 300 * days;
    let tickets = 250 * days;
    let total = hotel + food + transport + tickets;

    if (total > budget) {
        const scale = budget / total;
        hotel *= scale;
        food *= scale;
        transport *= scale;
        tickets *= scale;
        total = budget;
    }

    return {
        Hotel: Math.round(hotel),
        Food: Math.round(food),
        'Local Transport': Math.round(transport),
        'Entry Tickets': Math.round(tickets),
        Total: Math.round(total)
    };
}

function generateItinerary(destination, days, budget, interests) {
    const safeDays = Math.max(1, Math.min(14, days));
    const safeBudget = Math.max(1000, budget);
    const interestList = interests.length ? interests : ['Culture'];

    const places = collectPlaces(destination, interestList);
    const dayPlans = distributeAcrossDays(places, safeDays);
    const costs = estimateCosts(destination, safeDays, safeBudget);

    return {
        destination,
        days: safeDays,
        budget: safeBudget,
        interests: interestList.join(', '),
        hotel: HOTELS[destination] || 'Local budget hotels (₹800–1500/night)',
        dayPlans,
        costs
    };
}
