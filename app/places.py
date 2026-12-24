
from fastapi import APIRouter, HTTPException, Query

router = APIRouter(
    prefix="/api/places",
    tags=["City Explorer"]
)

# Initial places for Gwalior

PLACES = [
    {
        "id": 1,
        "name": "Gwalior Fort",
        "city": "Gwalior",
        "category": "Historical",
        "description": "A famous hilltop fort known for its history and architecture.",
        "address": "Gwalior Fort, Gwalior, Madhya Pradesh",
        "latitude": 26.2298,
        "longitude": 78.1734
    },
    {
        "id": 2,
        "name": "Jai Vilas Palace",
        "city": "Gwalior",
        "category": "Historical",
        "description": "A grand palace and museum showcasing royal heritage.",
        "address": "Lashkar, Gwalior, Madhya Pradesh",
        "latitude": 26.2038,
        "longitude": 78.1735
    },
    {
        "id": 3,
        "name": "Sun Temple",
        "city": "Gwalior",
        "category": "Religious",
        "description": "A beautiful temple inspired by the Konark Sun Temple.",
        "address": "Anand Nagar, Gwalior, Madhya Pradesh",
        "latitude": 26.2100,
        "longitude": 78.1950
    },
    {
        "id": 4,
        "name": "Gwalior Railway Station",
        "city": "Gwalior",
        "category": "Transport",
        "description": "Main railway station connecting Gwalior with other cities.",
        "address": "Railway Station Road, Gwalior, Madhya Pradesh",
        "latitude": 26.2150,
        "longitude": 78.1850
    },
    {
        "id": 5,
        "name": "MITS Gwalior",
        "city": "Gwalior",
        "category": "Education",
        "description": "Madhav Institute of Technology and Science, an engineering institute.",
        "address": "Racecourse Road, Gwalior, Madhya Pradesh"
    },
    {
        "id": 6,
        "name": "Jiwaji University",
        "city": "Gwalior",
        "category": "Education",
        "description": "A public university offering various undergraduate and postgraduate courses.",
        "address": "Mahalgaon, Gwalior, Madhya Pradesh"
    },
    {
        "id": 7,
        "name": "ABV-IIITM Gwalior",
        "city": "Gwalior",
        "category": "Education",
        "description": "An institute focused on information technology and management.",
        "address": "Morena Road, Gwalior, Madhya Pradesh"
    },
    {
        "id": 8,
        "name": "Gajra Raja Medical College",
        "city": "Gwalior",
        "category": "Healthcare",
        "description": "A medical college associated with healthcare and medical education.",
        "address": "Yadav Colony, Lashkar, Gwalior, Madhya Pradesh"
    },
    {
        "id": 9,
        "name": "J.A. Hospital",
        "city": "Gwalior",
        "category": "Healthcare",
        "description": "A major hospital serving patients in Gwalior.",
        "address": "Kampoo, Lashkar, Gwalior, Madhya Pradesh"
    },
    {
        "id": 10,
        "name": "Indian Coffee House",
        "city": "Gwalior",
        "category": "Food",
        "description": "A popular cafe serving coffee, snacks and meals.",
        "address": "Gwalior, Madhya Pradesh"
    },
    {
        "id": 11,
        "name": "Param Food Complex",
        "city": "Gwalior",
        "category": "Food",
        "description": "A food destination offering different dining options.",
        "address": "Gwalior, Madhya Pradesh"
    },
    {
        "id": 12,
        "name": "Maharaj Bada",
        "city": "Gwalior",
        "category": "Shopping",
        "description": "A famous central market area in Gwalior.",
        "address": "Jiwaji Chowk, Gwalior, Madhya Pradesh"
    },
    {
        "id": 13,
        "name": "Bada Market",
        "city": "Gwalior",
        "category": "Shopping",
        "description": "A traditional shopping market in Gwalior.",
        "address": "Chawri Bazar, Gwalior, Madhya Pradesh"
    },

    # Bhopal
    {
        "id": 14,
        "name": "Upper Lake",
        "city": "Bhopal",
        "category": "Tourist",
        "description": "A famous lake and recreational destination.",
        "address": "Upper Lake, Bhopal, Madhya Pradesh",
        "latitude": 23.2500,
        "longitude": 77.3500
    },
    {
        "id": 15,
        "name": "Taj-ul-Masajid",
        "city": "Bhopal",
        "category": "Religious",
        "description": "A prominent historic mosque in Bhopal.",
        "address": "Taj-ul-Masajid, Bhopal, Madhya Pradesh",
        "latitude": 23.2599,
        "longitude": 77.4033
    },
    {
        "id": 16,
        "name": "AIIMS Bhopal",
        "city": "Bhopal",
        "category": "Healthcare",
        "description": "A major medical institute and hospital.",
        "address": "Saket Nagar, Bhopal, Madhya Pradesh",
        "latitude": 23.2065,
        "longitude": 77.4575
    },

    # Indore
    {
        "id": 17,
        "name": "Rajwada Palace",
        "city": "Indore",
        "category": "Historical",
        "description": "A historic palace in the heart of Indore.",
        "address": "Rajwada, Indore, Madhya Pradesh",
        "latitude": 22.7177,
        "longitude": 75.8545
    },
    {
        "id": 18,
        "name": "Lal Bagh Palace",
        "city": "Indore",
        "category": "Historical",
        "description": "A royal palace known for its architecture.",
        "address": "Lal Bagh, Indore, Madhya Pradesh",
        "latitude": 22.6980,
        "longitude": 75.8330
    },
    {
        "id": 19,
        "name": "AIIMS Indore",
        "city": "Indore",
        "category": "Healthcare",
        "description": "A medical institute serving the region.",
        "address": "Indore, Madhya Pradesh",
        "latitude": 22.6270,
        "longitude": 75.8060
    },

    # Ujjain
    {
        "id": 20,
        "name": "Mahakaleshwar Temple",
        "city": "Ujjain",
        "category": "Religious",
        "description": "A famous temple dedicated to Lord Shiva.",
        "address": "Mahakal Marg, Ujjain, Madhya Pradesh",
        "latitude": 23.1828,
        "longitude": 75.7682
    },
    {
        "id": 21,
        "name": "Ram Ghat",
        "city": "Ujjain",
        "category": "Tourist",
        "description": "A historic bathing ghat on the Shipra River.",
        "address": "Ram Ghat, Ujjain, Madhya Pradesh",
        "latitude": 23.1815,
        "longitude": 75.7720
    },
    {
        "id": 22,
        "name": "Ujjain Railway Station",
        "city": "Ujjain",
        "category": "Transport",
        "description": "The main railway station of Ujjain.",
        "address": "Ujjain Railway Station, Madhya Pradesh",
        "latitude": 23.1825,
        "longitude": 75.7885
    },

    # Delhi
    {
        "id": 23,
        "name": "India Gate",
        "city": "Delhi",
        "category": "Historical",
        "description": "A famous war memorial and landmark.",
        "address": "Kartavya Path, New Delhi, India",
        "latitude": 28.6129,
        "longitude": 77.2295
    },
    {
        "id": 24,
        "name": "Red Fort",
        "city": "Delhi",
        "category": "Historical",
        "description": "A historic Mughal-era fort.",
        "address": "Netaji Subhash Marg, Delhi, India",
        "latitude": 28.6562,
        "longitude": 77.2410
    },
    {
        "id": 25,
        "name": "AIIMS Delhi",
        "city": "Delhi",
        "category": "Healthcare",
        "description": "A major medical institute and hospital.",
        "address": "Ansari Nagar, New Delhi, India",
        "latitude": 28.5672,
        "longitude": 77.2100
    },

    # More Bhopal places
    {
        "id": 26,
        "name": "Van Vihar National Park",
        "city": "Bhopal",
        "category": "Tourist",
        "description": "A national park and zoological area near Upper Lake.",
        "address": "Van Vihar, Bhopal, Madhya Pradesh",
        "latitude": 23.2380,
        "longitude": 77.3500
    },
    {
        "id": 27,
        "name": "Bharat Bhavan",
        "city": "Bhopal",
        "category": "Tourist",
        "description": "A multi-arts cultural centre.",
        "address": "Shamla Hills, Bhopal, Madhya Pradesh",
        "latitude": 23.2385,
        "longitude": 77.4010
    },
    {
        "id": 28,
        "name": "Tribal Museum",
        "city": "Bhopal",
        "category": "Historical",
        "description": "Museum showcasing tribal culture and heritage.",
        "address": "Shyamla Hills, Bhopal, Madhya Pradesh",
        "latitude": 23.2380,
        "longitude": 77.4020
    },
    {
        "id": 29,
        "name": "DB City Mall",
        "city": "Bhopal",
        "category": "Shopping",
        "description": "A major shopping and entertainment destination.",
        "address": "Maharana Pratap Nagar, Bhopal",
        "latitude": 23.2330,
        "longitude": 77.4300
    },
    {
        "id": 30,
        "name": "Rani Kamlapati Railway Station",
        "city": "Bhopal",
        "category": "Transport",
        "description": "A major railway station in Bhopal.",
        "address": "Habibganj, Bhopal, Madhya Pradesh",
        "latitude": 23.2220,
        "longitude": 77.4340
    },

    # More Indore places
    {
        "id": 31,
        "name": "Sarafa Bazaar",
        "city": "Indore",
        "category": "Food",
        "description": "A famous food street and night market.",
        "address": "Sarafa Bazaar, Indore, Madhya Pradesh",
        "latitude": 22.7170,
        "longitude": 75.8550
    },
    {
        "id": 32,
        "name": "Chappan Dukan",
        "city": "Indore",
        "category": "Food",
        "description": "A popular food destination with many eateries.",
        "address": "New Palasia, Indore, Madhya Pradesh",
        "latitude": 22.7270,
        "longitude": 75.8890
    },
    {
        "id": 33,
        "name": "Kanch Mandir",
        "city": "Indore",
        "category": "Religious",
        "description": "A Jain temple known for its glass decoration.",
        "address": "Itwaria Bazaar, Indore, Madhya Pradesh",
        "latitude": 22.7180,
        "longitude": 75.8560
    },
    {
        "id": 34,
        "name": "Annapurna Temple",
        "city": "Indore",
        "category": "Religious",
        "description": "A well-known temple in Indore.",
        "address": "Annapurna Road, Indore, Madhya Pradesh",
        "latitude": 22.6930,
        "longitude": 75.8550
    },
    {
        "id": 35,
        "name": "Central Museum",
        "city": "Indore",
        "category": "Historical",
        "description": "A museum displaying historical artefacts.",
        "address": "Navlakha, Indore, Madhya Pradesh",
        "latitude": 22.7100,
        "longitude": 75.8790
    },

    # More Ujjain places
    {
        "id": 36,
        "name": "Harsiddhi Temple",
        "city": "Ujjain",
        "category": "Religious",
        "description": "A famous temple near Mahakaleshwar Temple.",
        "address": "Harsiddhi Marg, Ujjain, Madhya Pradesh",
        "latitude": 23.1810,
        "longitude": 75.7680
    },
    {
        "id": 37,
        "name": "Kal Bhairav Temple",
        "city": "Ujjain",
        "category": "Religious",
        "description": "A well-known temple dedicated to Kal Bhairav.",
        "address": "Bhairavgarh, Ujjain, Madhya Pradesh",
        "latitude": 23.1900,
        "longitude": 75.7850
    },
    {
        "id": 38,
        "name": "Sandipani Ashram",
        "city": "Ujjain",
        "category": "Historical",
        "description": "A traditional ashram associated with ancient education.",
        "address": "Mangalnath Road, Ujjain, Madhya Pradesh",
        "latitude": 23.1990,
        "longitude": 75.7780
    },
    {
        "id": 39,
        "name": "Vedh Shala Observatory",
        "city": "Ujjain",
        "category": "Historical",
        "description": "An astronomical observatory established in the eighteenth century.",
        "address": "Jaisinghpura, Ujjain, Madhya Pradesh",
        "latitude": 23.1820,
        "longitude": 75.7680
    },
    {
        "id": 40,
        "name": "ISKCON Temple",
        "city": "Ujjain",
        "category": "Religious",
        "description": "A temple dedicated to Lord Krishna.",
        "address": "Mahashweta Nagar, Ujjain, Madhya Pradesh",
        "latitude": 23.1900,
        "longitude": 75.7850
    },

    # More Delhi places
    {
        "id": 41,
        "name": "Qutub Minar",
        "city": "Delhi",
        "category": "Historical",
        "description": "A UNESCO World Heritage monument.",
        "address": "Mehrauli, New Delhi, India",
        "latitude": 28.5245,
        "longitude": 77.1855
    },
    {
        "id": 42,
        "name": "Humayun's Tomb",
        "city": "Delhi",
        "category": "Historical",
        "description": "A famous Mughal-era garden tomb.",
        "address": "Nizamuddin East, New Delhi, India",
        "latitude": 28.5933,
        "longitude": 77.2507
    },
    {
        "id": 43,
        "name": "Lotus Temple",
        "city": "Delhi",
        "category": "Religious",
        "description": "A well-known Bahá'í House of Worship.",
        "address": "Kalkaji, New Delhi, India",
        "latitude": 28.5535,
        "longitude": 77.2588
    },
    {
        "id": 44,
        "name": "Akshardham Temple",
        "city": "Delhi",
        "category": "Religious",
        "description": "A large temple complex known for its architecture.",
        "address": "Pandav Nagar, New Delhi, India",
        "latitude": 28.6127,
        "longitude": 77.2773
    },
    {
        "id": 45,
        "name": "Connaught Place",
        "city": "Delhi",
        "category": "Shopping",
        "description": "A major commercial and shopping district.",
        "address": "Connaught Place, New Delhi, India",
        "latitude": 28.6315,
        "longitude": 77.2167
    },

    # Additional Gwalior location
    {
        "id": 46,
        "name": "Gwalior Head Post Office",
        "city": "Gwalior",
        "category": "Essentials",
        "description": "Main postal service facility in Gwalior.",
        "address": "Lashkar, Gwalior, Madhya Pradesh",
        "latitude": 26.2030,
        "longitude": 78.1750
    },

    # Additional Bhopal locations
    {
        "id": 47,
        "name": "Manohar Dairy",
        "city": "Bhopal",
        "category": "Food",
        "description": "Popular food and sweets destination.",
        "address": "New Market, Bhopal, Madhya Pradesh",
        "latitude": 23.2350,
        "longitude": 77.4020
    },
    {
        "id": 48,
        "name": "New Market",
        "city": "Bhopal",
        "category": "Shopping",
        "description": "Popular shopping area in Bhopal.",
        "address": "New Market, Bhopal, Madhya Pradesh",
        "latitude": 23.2350,
        "longitude": 77.4020
    },
    {
        "id": 49,
        "name": "Bhopal Head Post Office",
        "city": "Bhopal",
        "category": "Essentials",
        "description": "Postal and public mailing services.",
        "address": "Bhopal, Madhya Pradesh",
        "latitude": 23.2600,
        "longitude": 77.4100
    },

    # Additional Indore locations
    {
        "id": 50,
        "name": "Apna Sweets",
        "city": "Indore",
        "category": "Food",
        "description": "Popular sweets and food destination.",
        "address": "Indore, Madhya Pradesh",
        "latitude": 22.7250,
        "longitude": 75.8800
    },
    {
        "id": 51,
        "name": "Treasure Island Mall",
        "city": "Indore",
        "category": "Shopping",
        "description": "Shopping and entertainment destination.",
        "address": "MG Road, Indore, Madhya Pradesh",
        "latitude": 22.7180,
        "longitude": 75.8790
    },
    {
        "id": 52,
        "name": "Indore Head Post Office",
        "city": "Indore",
        "category": "Essentials",
        "description": "Postal services in central Indore.",
        "address": "Indore, Madhya Pradesh",
        "latitude": 22.7180,
        "longitude": 75.8580
    },

    # Additional Ujjain locations
    {
        "id": 53,
        "name": "Apna Sweets Ujjain",
        "city": "Ujjain",
        "category": "Food",
        "description": "Food and sweets destination.",
        "address": "Ujjain, Madhya Pradesh",
        "latitude": 23.1800,
        "longitude": 75.7800
    },
    {
        "id": 54,
        "name": "Freeganj Market",
        "city": "Ujjain",
        "category": "Shopping",
        "description": "A popular shopping and commercial area.",
        "address": "Freeganj, Ujjain, Madhya Pradesh",
        "latitude": 23.1800,
        "longitude": 75.7900
    },
    {
        "id": 55,
        "name": "Ujjain Head Post Office",
        "city": "Ujjain",
        "category": "Essentials",
        "description": "Postal services for local residents.",
        "address": "Ujjain, Madhya Pradesh",
        "latitude": 23.1800,
        "longitude": 75.7800
    },

    # Additional Delhi locations
    {
        "id": 56,
        "name": "Karim's",
        "city": "Delhi",
        "category": "Food",
        "description": "Well-known traditional food restaurant.",
        "address": "Jama Masjid, Old Delhi, India",
        "latitude": 28.6500,
        "longitude": 77.2330
    },
    {
        "id": 57,
        "name": "Select Citywalk",
        "city": "Delhi",
        "category": "Shopping",
        "description": "Shopping mall with retail and entertainment.",
        "address": "Saket, New Delhi, India",
        "latitude": 28.5280,
        "longitude": 77.2190
    },
    {
        "id": 58,
        "name": "New Delhi Head Post Office",
        "city": "Delhi",
        "category": "Essentials",
        "description": "Postal services in New Delhi.",
        "address": "New Delhi, India",
        "latitude": 28.6300,
        "longitude": 77.2200
    }

]



@router.get("/")
def get_places(
    city: str = Query(default="Gwalior"),
    category: str | None = None
):
    results = [
        place for place in PLACES
        if place["city"].lower() == city.lower()
    ]

    if category:
        results = [
            place for place in results
            if place["category"].lower() == category.lower()
        ]

    return {
        "total": len(results),
        "places": results
    }




@router.get("/categories")
def get_categories():
    return {
        "categories": [
            "All",
            "Historical",
            "Religious",
            "Tourist",
            "Education",
            "Healthcare",
            "Food",
            "Shopping",
            "Transport",
            "Essentials"
        ]
    }

@router.get("/{place_id}")
def get_place(place_id: int):
    for place in PLACES:
        if place["id"] == place_id:
            return place

    raise HTTPException(
        status_code=404,
        detail="Place not found"
    )
