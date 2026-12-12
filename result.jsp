<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ page import="java.util.*" %>
<%
    String destination = (String) request.getAttribute("destination");
    Integer days = (Integer) request.getAttribute("days");
    Double budget = (Double) request.getAttribute("budget");
    String interests = (String) request.getAttribute("interests");
    String hotel = (String) request.getAttribute("hotel");
    List<Map<String, Object>> dayPlans = (List<Map<String, Object>>) request.getAttribute("dayPlans");
    Map<String, Double> costs = (Map<String, Double>) request.getAttribute("costs");

    if (destination == null) {
        response.sendRedirect("planner.html");
        return;
    }
%>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Itinerary – <%= destination %> | SmartTrip</title>
    <link rel="stylesheet" href="style.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="index.html" class="logo">
                <span class="logo-icon">✈</span> SmartTrip
            </a>
            <ul class="nav-links">
                <li><a href="index.html">Home</a></li>
                <li><a href="planner.html">Plan Trip</a></li>
            </ul>
            <button class="menu-toggle" aria-label="Toggle menu">☰</button>
        </div>
    </nav>

    <main class="result-page" id="printArea">
        <div class="container">
            <div class="result-header">
                <p class="result-tag">Your personalized plan is ready!</p>
                <h1>Trip to <span class="highlight"><%= destination %></span></h1>
                <div class="result-meta">
                    <span>📅 <%= days %> Days</span>
                    <span>💰 Budget: ₹<%= String.format("%,.0f", budget) %></span>
                    <span>❤️ <%= interests %></span>
                </div>
            </div>

            <section class="itinerary-section">
                <h2 class="section-title">Day-wise Itinerary</h2>
                <div class="itinerary-grid">
                    <% for (Map<String, Object> dayPlan : dayPlans) {
                        int dayNum = (Integer) dayPlan.get("dayNumber");
                        List<String> places = (List<String>) dayPlan.get("places");
                    %>
                    <div class="day-card">
                        <div class="day-badge">Day <%= dayNum %></div>
                        <ul class="place-list">
                            <% for (String place : places) { %>
                            <li><span class="place-icon">📍</span> <%= place %></li>
                            <% } %>
                        </ul>
                    </div>
                    <% } %>
                </div>
            </section>

            <div class="result-details">
                <section class="hotel-section">
                    <h2 class="section-title">Hotel Recommendation</h2>
                    <div class="hotel-card">
                        <span class="hotel-icon">🏨</span>
                        <p><%= hotel %></p>
                    </div>
                </section>

                <section class="cost-section">
                    <h2 class="section-title">Estimated Cost</h2>
                    <div class="cost-table">
                        <table>
                            <thead>
                                <tr>
                                    <th>Item</th>
                                    <th>Cost</th>
                                </tr>
                            </thead>
                            <tbody>
                                <% for (Map.Entry<String, Double> entry : costs.entrySet()) {
                                    boolean isTotal = "Total".equals(entry.getKey());
                                %>
                                <tr class="<%= isTotal ? "total-row" : "" %>">
                                    <td><%= entry.getKey() %></td>
                                    <td>₹<%= String.format("%,.0f", entry.getValue()) %></td>
                                </tr>
                                <% } %>
                            </tbody>
                        </table>
                    </div>
                </section>
            </div>

            <div class="result-actions">
                <button type="button" class="btn btn-primary" id="saveBtn">❤️ Save Itinerary</button>
                <button type="button" class="btn btn-outline" id="downloadBtn">📄 Download Plan</button>
                <button type="button" class="btn btn-outline" id="printBtn">🖨️ Print</button>
                <a href="planner.html" class="btn btn-secondary">Plan Another Trip</a>
            </div>

            <div id="saveToast" class="toast hidden">Itinerary saved to favorites!</div>
        </div>
    </main>

    <footer class="footer">
        <div class="container footer-content">
            <div class="footer-brand">
                <span class="logo-icon">✈</span> SmartTrip
                <p>Tourist Itinerary Planner</p>
            </div>
            <div class="footer-links">
                <a href="index.html">Home</a>
                <a href="planner.html">Plan Trip</a>
            </div>
        </div>
        <div class="footer-bottom">
            <p>&copy; 2026 SmartTrip. Built for educational mini-project.</p>
        </div>
    </footer>

    <script>
        const tripData = {
            destination: "<%= destination %>",
            days: <%= days %>,
            budget: <%= budget %>,
            interests: "<%= interests %>",
            hotel: "<%= hotel.replace("\"", "\\\"") %>",
            dayPlans: [
                <% for (int i = 0; i < dayPlans.size(); i++) {
                    Map<String, Object> dp = dayPlans.get(i);
                    List<String> pl = (List<String>) dp.get("places");
                %>
                {
                    day: <%= dp.get("dayNumber") %>,
                    places: [<% for (int j = 0; j < pl.size(); j++) { %>"<%= pl.get(j).replace("\"", "\\\"") %>"<% if (j < pl.size()-1) { %>,<% } %><% } %>]
                }<% if (i < dayPlans.size()-1) { %>,<% } %>
                <% } %>
            ],
            costs: {
                <% int ci = 0; for (Map.Entry<String, Double> e : costs.entrySet()) { %>
                "<%= e.getKey() %>": <%= e.getValue() %><% if (++ci < costs.size()) { %>,<% } %>
                <% } %>
            }
        };
    </script>
    <script src="script.js"></script>
</body>
</html>
