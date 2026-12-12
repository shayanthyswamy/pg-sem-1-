# SmartTrip – Tourist Itinerary Planner

A web-based travel planning application built with **HTML, CSS, JavaScript, and Java Servlet**. Users enter destination, travel days, budget, and interests to receive a personalized day-wise itinerary with hotel suggestions and cost estimates.

## Project Structure

```
SmartTrip/
├── index.html              # Home page
├── planner.html            # Trip planning form
├── result.jsp              # Generated itinerary display
├── style.css               # Responsive travel-themed UI
├── script.js               # Validation, preview, save & download
├── WEB-INF/
│   └── web.xml             # Servlet configuration
├── src/main/java/com/smarttrip/
│   └── GenerateItineraryServlet.java
└── README.md
```

## Features

- **Home Module** – Introduction, featured destinations, navigation
- **Trip Planning** – Destination, days, budget, interest selection
- **Itinerary Generation** – Java Servlet builds day-wise schedules
- **Result Display** – Places, hotels, cost breakdown
- **Save & Download** – Save to browser localStorage, download as text file, print

## Supported Destinations

| Destination | Highlights |
|-------------|------------|
| Mysore | Palace, Chamundi Hills, Brindavan Gardens |
| Goa | Beaches, forts, water sports |
| Jaipur | Amber Fort, Hawa Mahal, bazaars |
| Ooty | Tea gardens, Botanical Gardens |
| Delhi | Red Fort, India Gate, street food |

## Requirements

- **Java JDK 17+**
- **Apache Tomcat 10+** (Jakarta EE)
- Jakarta Servlet API (included with Tomcat)

## Build & Deploy

### Option 1: Manual Deployment

1. **Compile the servlet:**

```bash
# From project root — set CATALINA_HOME to your Tomcat install path
javac -cp "%CATALINA_HOME%\lib\servlet-api.jar" -d WEB-INF\classes src\main\java\com\smarttrip\GenerateItineraryServlet.java
```

On Linux/Mac:

```bash
javac -cp "$CATALINA_HOME/lib/servlet-api.jar" -d WEB-INF/classes src/main/java/com/smarttrip/GenerateItineraryServlet.java
```

2. **Deploy to Tomcat:**

Copy the entire project folder to Tomcat's `webapps` directory as `SmartTrip`:

```
copy project folder → %CATALINA_HOME%\webapps\SmartTrip\
```

3. **Start Tomcat** and open:

```
http://localhost:8080/SmartTrip/
```

### Option 2: Using build.bat (Windows)

```bat
build.bat
```

Then copy the folder to `webapps\SmartTrip\` and start Tomcat.

## How It Works

1. User opens **index.html** and navigates to **planner.html**
2. User fills destination, days, budget, and interests
3. **JavaScript** validates the form and shows a live preview
4. Form POSTs to `/generateItinerary` servlet
5. **GenerateItineraryServlet** matches attractions by interest and distributes them across days
6. **result.jsp** displays the itinerary, hotel, and cost estimate
7. User can save, download, or print the plan

## Sample Input

| Field | Example |
|-------|---------|
| Destination | Mysore |
| Days | 3 |
| Budget | ₹5000 |
| Interests | Nature, Food, Culture |

## Technologies

| Technology | Purpose |
|------------|---------|
| HTML | Web pages and forms |
| CSS | Responsive UI with Flexbox/Grid |
| JavaScript | Validation, preview, save/download |
| Java Servlet | Itinerary generation logic |
| JSP | Dynamic result rendering |
| Apache Tomcat | Application server |

## Future Enhancements

- Google Maps integration
- Weather forecast API
- User login and trip history
- PDF export
- AI-based recommendations

---

Built for college mini-projects, web technology labs, and semester presentations.
