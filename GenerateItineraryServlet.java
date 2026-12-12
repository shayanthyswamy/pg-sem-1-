package com.smarttrip;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.util.*;

/**
 * SmartTrip – Generate Itinerary Servlet
 * Processes trip form data and forwards to result.jsp
 */
@WebServlet("/generateItinerary")
public class GenerateItineraryServlet extends HttpServlet {

    private static final Map<String, List<String>> ATTRACTIONS = new LinkedHashMap<>();
    private static final Map<String, String> HOTELS = new LinkedHashMap<>();

    static {
        ATTRACTIONS.put("Mysore-Nature", Arrays.asList("Chamundi Hills", "Brindavan Gardens", "KRS Dam", "Karighatta Viewpoint"));
        ATTRACTIONS.put("Mysore-Food", Arrays.asList("Devaraja Market food walk", "Mysore street food tour", "Mylari Dosa breakfast"));
        ATTRACTIONS.put("Mysore-Adventure", Arrays.asList("Chamundi Hills trek", "Boating at KRS Dam", "Cycling around Mysore Palace"));
        ATTRACTIONS.put("Mysore-Shopping", Arrays.asList("Devaraja Market", "Mysore silk shopping", "Sandalwood crafts at Cauvery Emporium"));
        ATTRACTIONS.put("Mysore-Culture", Arrays.asList("Mysore Palace", "St. Philomena's Church", "Mysore Zoo", "Jaganmohan Palace"));
        HOTELS.put("Mysore", "Hotel Pai Vista / Radisson Blu (₹800–2000/night)");

        ATTRACTIONS.put("Goa-Nature", Arrays.asList("Dudhsagar Falls", "Spice Plantation tour", "Salim Ali Bird Sanctuary"));
        ATTRACTIONS.put("Goa-Food", Arrays.asList("Beach shack seafood dinner", "Fontainhas Portuguese food walk", "Goan fish thali lunch"));
        ATTRACTIONS.put("Goa-Adventure", Arrays.asList("Water sports at Baga Beach", "Scuba diving at Grande Island", "Parasailing at Calangute"));
        ATTRACTIONS.put("Goa-Shopping", Arrays.asList("Anjuna Flea Market", "Mapusa Market", "Beachside souvenir stalls"));
        ATTRACTIONS.put("Goa-Culture", Arrays.asList("Basilica of Bom Jesus", "Fort Aguada", "Old Goa churches tour", "Fontainhas heritage walk"));
        HOTELS.put("Goa", "Taj Holiday Village / Calangute beach resorts (₹1500–3500/night)");

        ATTRACTIONS.put("Jaipur-Nature", Arrays.asList("Nahargarh sunset point", "Jhalana Leopard Safari", "Sisodia Rani Garden"));
        ATTRACTIONS.put("Jaipur-Food", Arrays.asList("Lassiwala on MI Road", "Dal Baati Churma at Chokhi Dhani", "Old city street food"));
        ATTRACTIONS.put("Jaipur-Adventure", Arrays.asList("Hot air balloon ride", "Elephant ride at Amber Fort", "ATV at Nahargarh"));
        ATTRACTIONS.put("Jaipur-Shopping", Arrays.asList("Johari Bazaar jewelry", "Bapu Bazaar textiles", "Tripolia Bazaar handicrafts"));
        ATTRACTIONS.put("Jaipur-Culture", Arrays.asList("Amber Fort", "Hawa Mahal", "City Palace", "Jantar Mantar"));
        HOTELS.put("Jaipur", "ITC Rajputana / Heritage havelis (₹1200–2800/night)");

        ATTRACTIONS.put("Ooty-Nature", Arrays.asList("Botanical Gardens", "Doddabetta Peak", "Pykara Lake & Falls", "Emerald Lake"));
        ATTRACTIONS.put("Ooty-Food", Arrays.asList("Homemade chocolates at Main Bazaar", "Tea estate tasting", "Local bakery treats"));
        ATTRACTIONS.put("Ooty-Adventure", Arrays.asList("Nilgiri Mountain Railway", "Trekking at Mukurthi", "Boating at Pykara Lake"));
        ATTRACTIONS.put("Ooty-Shopping", Arrays.asList("Tea & spice shopping", "Handmade chocolates", "Toda tribal crafts"));
        ATTRACTIONS.put("Ooty-Culture", Arrays.asList("Rose Garden", "St. Stephen's Church", "Wax World Museum", "Thread Garden"));
        HOTELS.put("Ooty", "Savoy Ooty / Sterling Fern Hill (₹1500–3000/night)");

        ATTRACTIONS.put("Delhi-Nature", Arrays.asList("Lodhi Garden morning walk", "Garden of Five Senses", "Yamuna Biodiversity Park"));
        ATTRACTIONS.put("Delhi-Food", Arrays.asList("Paranthe Wali Gali", "Karim's Old Delhi", "Connaught Place food crawl"));
        ATTRACTIONS.put("Delhi-Adventure", Arrays.asList("Qutub Minar climb", "Cycle tour of Old Delhi", "Hot air balloon at Damdama"));
        ATTRACTIONS.put("Delhi-Shopping", Arrays.asList("Chandni Chowk bazaar", "Dilli Haat crafts", "Sarojini Nagar market"));
        ATTRACTIONS.put("Delhi-Culture", Arrays.asList("Red Fort", "India Gate", "Humayun's Tomb", "Qutub Minar", "Lotus Temple"));
        HOTELS.put("Delhi", "The Lalit / Hotel Bloomrooms (₹1000–2500/night)");
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");

        String destination = request.getParameter("destination");
        String daysStr = request.getParameter("days");
        String budgetStr = request.getParameter("budget");
        String[] interests = request.getParameterValues("interests");

        int days = 3;
        double budget = 5000;

        try {
            days = Integer.parseInt(daysStr);
            days = Math.max(1, Math.min(14, days));
        } catch (NumberFormatException ignored) {}

        try {
            budget = Double.parseDouble(budgetStr);
            if (budget < 1000) budget = 1000;
        } catch (NumberFormatException ignored) {}

        if (destination == null || destination.trim().isEmpty()) {
            destination = "Mysore";
        }
        destination = destination.trim();

        List<String> interestList = new ArrayList<>();
        if (interests != null) {
            for (String interest : interests) {
                interestList.add(interest.trim());
            }
        }
        if (interestList.isEmpty()) {
            interestList.add("Culture");
        }

        List<String> allPlaces = collectPlaces(destination, interestList);
        List<Map<String, Object>> dayPlans = distributeAcrossDays(allPlaces, days);
        Map<String, Double> costs = estimateCosts(destination, days, budget);

        request.setAttribute("destination", destination);
        request.setAttribute("days", days);
        request.setAttribute("budget", budget);
        request.setAttribute("interests", String.join(", ", interestList));
        request.setAttribute("dayPlans", dayPlans);
        request.setAttribute("hotel", HOTELS.getOrDefault(destination, "Local budget hotels (₹800–1500/night)"));
        request.setAttribute("costs", costs);

        request.getRequestDispatcher("result.jsp").forward(request, response);
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        response.sendRedirect("planner.html");
    }

    private List<String> collectPlaces(String destination, List<String> interests) {
        Set<String> places = new LinkedHashSet<>();
        for (String interest : interests) {
            List<String> categoryPlaces = ATTRACTIONS.get(destination + "-" + interest);
            if (categoryPlaces != null) places.addAll(categoryPlaces);
        }
        if (places.isEmpty()) {
            ATTRACTIONS.entrySet().stream()
                .filter(e -> e.getKey().startsWith(destination + "-"))
                .forEach(e -> places.addAll(e.getValue()));
        }
        if (places.isEmpty()) {
            places.addAll(Arrays.asList("Local sightseeing tour", "Popular market visit", "Heritage walk", "Evening leisure time"));
        }
        return new ArrayList<>(places);
    }

    private List<Map<String, Object>> distributeAcrossDays(List<String> places, int days) {
        List<Map<String, Object>> dayPlans = new ArrayList<>();
        int index = 0;
        int perDay = Math.max(2, (int) Math.ceil((double) places.size() / days));

        for (int d = 1; d <= days; d++) {
            Map<String, Object> day = new LinkedHashMap<>();
            day.put("dayNumber", d);
            List<String> dayPlaces = new ArrayList<>();
            for (int i = 0; i < perDay && index < places.size(); i++) {
                dayPlaces.add(places.get(index++));
            }
            if (dayPlaces.isEmpty()) {
                dayPlaces.add(d == days ? "Shopping and return journey" : "Free exploration & local cafes");
            }
            day.put("places", dayPlaces);
            dayPlans.add(day);
        }
        return dayPlans;
    }

    private Map<String, Double> estimateCosts(String destination, int days, double budget) {
        Map<String, Double> costs = new LinkedHashMap<>();
        double hotelPerDay = switch (destination) {
            case "Goa" -> 1800; case "Jaipur" -> 1500; case "Ooty" -> 1600; case "Delhi" -> 1400; default -> 1200;
        };
        double hotel = hotelPerDay * Math.max(1, days - 1);
        double food = 400 * days, transport = 300 * days, tickets = 250 * days;
        double total = hotel + food + transport + tickets;
        if (total > budget) {
            double scale = budget / total;
            hotel *= scale; food *= scale; transport *= scale; tickets *= scale;
            total = budget;
        }
        costs.put("Hotel", Math.round(hotel));
        costs.put("Food", Math.round(food));
        costs.put("Local Transport", Math.round(transport));
        costs.put("Entry Tickets", Math.round(tickets));
        costs.put("Total", Math.round(total));
        return costs;
    }
}
