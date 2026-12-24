const API = "";
let aiChatHistory = [];
const DEFAULT = {latitude:26.2183, longitude:78.1828};
const $ = id => document.getElementById(id);
async function request(path, options={}) {
  const response = await fetch(API + path, {headers:{"Content-Type":"application/json"}, ...options});
  const data = await response.json().catch(()=>({detail:"Unexpected server response"}));
  if (!response.ok) throw new Error(data.detail || `Request failed (${response.status})`);
  return data;
}
async function loadReports() {
    const city = $("citySelector").value;

    const data = await request(
        `/api/reports?city=${encodeURIComponent(city)}`
    );

    $("totalReports").textContent = data.total;

    const rows = data.reports;

    $("pendingReports").textContent =
        rows.filter(r => r.status === "Pending").length;

    $("progressReports").textContent =
        rows.filter(r => r.status === "In Progress").length;

    $("resolvedReports").textContent =
        rows.filter(r => r.status === "Resolved").length;

    $("reportRows").innerHTML = rows.length
        ? rows.map(r => `
            <tr>
                <td>
                    <span class="report-title">${escapeHtml(r.title)}</span>
                    <br><small>#${r.id}</small>
                </td>
                <td>${escapeHtml(r.category)}</td>
                <td>${escapeHtml(r.location)}</td>
                <td>
                    <span class="status ${r.status.replace(" ", ".")}">
                        ${r.status}
                    </span>
                </td>
                <td>${r.created_at || "—"}</td>
                <td>
                    <button class="action-btn"
                        onclick="resolveReport(${r.id}, '${r.status}')">
                        ${r.status === "Resolved" ? "Resolved" : "Mark resolved"}
                    </button>
                </td>
            </tr>
        `).join("")
        : `<tr><td colspan="6" class="empty">
            No reports found for ${escapeHtml(city)}.
           </td></tr>`;
}
function escapeHtml(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
async function resolveReport(id,status){if(status==="Resolved")return;try{await request(`/api/reports/${id}`,{method:"PATCH",body:JSON.stringify({status:"Resolved"})});await refreshAll();}catch(e){alert(e.message)}}
async function loadAnalytics(){
 const a=await request(`/api/analytics/summary?city=${encodeURIComponent($("citySelector").value)}`);
 const entries=Object.entries(a.category_breakdown||{});const max=Math.max(1,...entries.map(x=>x[1]));
 $("categoryBars").innerHTML=entries.length?entries.map(([name,n])=>`<div class="bar-row"><span>${escapeHtml(name)}</span><div class="bar-track"><div class="bar-fill" style="width:${n/max*100}%"></div></div><b>${n}</b></div>`).join(""):"<p class='muted'>No report data yet.</p>";
 $("analyticsSummary").innerHTML=`<div><span>Total reports</span><b>${a.total_reports}</b></div>`+Object.entries(a.status_breakdown||{}).map(([k,v])=>`<div><span>${escapeHtml(k)}</span><b>${v}</b></div>`).join("");
}

function getSelectedCity() {
    return $("citySelector").value;
}

async function loadWeather() {
    try {
        const city = getSelectedCity();
        const d = await request(`/api/live/weather?city=${encodeURIComponent(city)}`);
        const c = d.current || {};

        $("temperature").textContent = `${c.temperature_2m ?? "--"}°C`;
        $("weatherText").textContent = `Feels like ${c.apparent_temperature ?? "--"}°C`;
        $("humidity").textContent = `${c.relative_humidity_2m ?? "--"}%`;
        $("wind").textContent = `${c.wind_speed_10m ?? "--"} km/h`;
    } catch (e) {
        $("weatherText").textContent = "Weather data unavailable";
    }
}

async function loadAir() {
    try {
        const city = getSelectedCity();
        const d = await request(`/api/live/air-quality?city=${encodeURIComponent(city)}`);
        const c = d.current || {};

        $("aqi").textContent = c.us_aqi ?? "--";
        $("aqiText").textContent = "US Air Quality Index";
        $("pm25").textContent = `${c.pm2_5 ?? "--"} μg/m³`;
        $("pm10").textContent = `${c.pm10 ?? "--"} μg/m³`;
    } catch (e) {
        $("aqiText").textContent = "Air quality data unavailable";
    }
}

async function loadTraffic() {
    try {
        const city = getSelectedCity();
        const d = await request(`/api/live/traffic?city=${encodeURIComponent(city)}`);
        const f = d.flowSegmentData || {};

        $("trafficSpeed").textContent = `${f.currentSpeed ?? "--"} km/h`;
        $("trafficText").textContent = "Current traffic speed";
        $("freeFlow").textContent = `${f.freeFlowSpeed ?? "--"} km/h`;
        $("travelTime").textContent = `${f.currentTravelTime ?? "--"} sec`;
    } catch (e) {
        $("trafficText").textContent = "Traffic data unavailable";
    }
}

async function refreshAll(){try{await Promise.all([loadReports(),loadAnalytics(),loadWeather(),loadAir(),loadTraffic()]);}catch(e){console.error(e)}}
$("reportForm").addEventListener("submit",async e=>{e.preventDefault();const form=new FormData(e.target);const body=Object.fromEntries(form.entries()); body.city = $("citySelector").value; $("formMessage").textContent="Submitting…";try{await request("/api/reports",{method:"POST",body:JSON.stringify(body)});e.target.reset();$("formMessage").textContent="Report submitted successfully!";await refreshAll();}catch(err){$("formMessage").textContent=err.message;}});
$("citySelector").addEventListener("change", function () {
    Promise.all([
        loadWeather(),
        loadAir(),
        loadTraffic(),
        loadPlaces(),
        loadReports(),
        loadAnalytics()
    ]);
});

refreshAll();

let allPlaces = [];
let activePlaceCategory = "All";

async function loadPlaces() {
    const city = $("citySelector").value;
    const container = document.getElementById("placesContainer");

    container.innerHTML = "<p>Loading places...</p>";

    try {
        const response = await fetch(
            `/api/places/?city=${encodeURIComponent(city)}`
        );

        if (!response.ok) {
            throw new Error("Could not load places");
        }

        const data = await response.json();
        allPlaces = data.places || [];
        renderPlaces();

    } catch (error) {
        container.innerHTML = `<p>${escapeHtml(error.message)}</p>`;
    }
}

function filterPlaces(category) {
    activePlaceCategory = category;
    renderPlaces();
}

function renderPlaces() {
    const container = document.getElementById("placesContainer");

    const filtered = activePlaceCategory === "All"
        ? allPlaces
        : allPlaces.filter(place =>
            place.category.toLowerCase() === activePlaceCategory.toLowerCase()
        );
updateCityMap(filtered);
    if (filtered.length === 0) {
        container.innerHTML = "<p>No places found in this category yet.</p>";
        return;
    }

    container.innerHTML = filtered.map(place => `
        <article class="place-card">
            <div class="place-card-content">
                <span class="place-category">${escapeHtml(place.category)}</span>
                <h3>${escapeHtml(place.name)}</h3>
                <p>${escapeHtml(place.description)}</p>
                <small>${escapeHtml(place.address)}</small>
                <a href="https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(
    place.latitude && place.longitude
        ? place.latitude + ',' + place.longitude
        : place.address + ', ' + place.city
)}"
   target="_blank" rel="noopener">
   Get directions
</a>
            </div>
        </article>
    `).join("");
}


// Initialize CityWatch interactive map
let cityMap = null;
let placeMarkers = [];

function initializeCityMap() {
    if (typeof L === "undefined") {
        console.error("Leaflet library is not loaded.");
        return;
    }

    const mapElement = document.getElementById("cityMap");

    if (!mapElement) return;

    if (cityMap) return;

    cityMap = L.map("cityMap").setView([26.2183, 78.1828], 13);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(cityMap);
}

// Display places that have verified coordinates

function updateCityMap(places) {
    if (!cityMap) return;

    // Remove old city markers
    placeMarkers.forEach(marker => cityMap.removeLayer(marker));
    placeMarkers = [];

    // Add markers for places with coordinates
    places.forEach(place => {
        if (
            typeof place.latitude !== "number" ||
            typeof place.longitude !== "number"
        ) {
            return;
        }

        const marker = L.marker([
            place.latitude,
            place.longitude
        ]).addTo(cityMap);

        marker.bindPopup(`
            <strong>${escapeHtml(place.name)}</strong>
            <p>${escapeHtml(place.category)}</p>
            <p>${escapeHtml(place.address)}</p>
        `);

        placeMarkers.push(marker);
    });

    // Move map to selected city's location
    const cityCoordinates = {
        Gwalior: [26.2183, 78.1828],
        Bhopal: [23.2599, 77.4126],
        Indore: [22.7196, 75.8577],
        Ujjain: [23.1765, 75.7885],
        Delhi: [28.6139, 77.2090]
    };

    const selectedCity = $("citySelector").value;
    const coordinates = cityCoordinates[selectedCity];

    if (coordinates) {
        cityMap.setView(coordinates, 12);
    }
}


initializeCityMap();

loadPlaces();

// ===================================
// CITYWATCH GEMINI AI ASSISTANT
// ===================================

async function askCityAI() {
    const input = document.getElementById("aiQuestion");
    const messages = document.getElementById("aiMessages");

    if (!input || !messages) {
        console.error("AI chat HTML elements not found.");
        return;
    }

    const question = input.value.trim();

    if (!question) {
        alert("Please enter a question.");
        return;
    }

    messages.innerHTML += `
        <p class="user-message">${escapeHtml(question)}</p>
        <p id="aiLoading" class="ai-message">Thinking...</p>
    `;

    input.value = "";

    try {
        const response = await fetch("/api/ai/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
    question: question,
    history: aiChatHistory.slice(-10)
})
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "AI request failed");
        }
aiChatHistory.push(
    { role: "user", text: question },
    { role: "model", text: data.answer }
);
        document.getElementById("aiLoading")?.remove();

        messages.innerHTML += `
            <p class="ai-message">
                ${escapeHtml(data.answer)}
            </p>
        `;

    } catch (error) {
        document.getElementById("aiLoading")?.remove();

        messages.innerHTML += `
            <p class="ai-message">
                Sorry, something went wrong: ${escapeHtml(error.message)}
            </p>
        `;
    }
}
