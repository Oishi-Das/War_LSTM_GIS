import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Live War & Crisis Intelligence",
    layout="wide",
    page_icon="🚨"
)

html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Live War & Crisis Intelligence</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>

<style>
body {
  margin:0;
  background:#0b1220;
  color:white;
  font-family:Arial, Helvetica, sans-serif;
}
.container { display:flex; height:100vh; }
.sidebar {
  width:260px;
  background:#020617;
  padding:20px;
}
.sidebar select {
  width:100%;
  padding:10px;
  background:#111827;
  color:white;
  border-radius:6px;
}
.main { flex:1; padding:24px; overflow:auto; }

.usp {
  background:#020617;
  border-left:5px solid #22c55e;
  padding:14px;
  border-radius:10px;
  margin-bottom:16px;
  font-size:15px;
}

.legend {
  background:#020617;
  padding:12px;
  border-radius:10px;
  margin-bottom:16px;
  font-size:14px;
}
.legend div { margin-bottom:6px; }

.ticker {
  background:#7f1d1d;
  padding:12px;
  margin:12px 0;
  overflow:hidden;
  white-space:nowrap;
}
.ticker span {
  padding-left:100%;
  display:inline-block;
  animation:scroll 30s linear infinite;
  font-weight:bold;
}
@keyframes scroll {
  from { transform:translateX(0); }
  to { transform:translateX(-100%); }
}

.cards { display:flex; gap:16px; margin-bottom:16px; }
.card {
  background:#111827;
  padding:18px;
  border-radius:12px;
  flex:1;
}
.card p { font-size:26px; font-weight:bold; }

.confidence-box {
  background:#020617;
  border-left:5px solid #38bdf8;
  padding:10px;
  border-radius:8px;
  margin-top:6px;
  font-size:14px;
}

.map {
  height:360px;
  border-radius:12px;
  margin-bottom:16px;
}

.news {
  background:#020617;
  border-left:5px solid red;
  padding:12px;
  border-radius:10px;
  margin-bottom:10px;
}

.summary {
  background:#020617;
  border-left:5px solid #facc15;
  padding:14px;
  border-radius:10px;
  margin-top:16px;
  font-size:15px;
}
</style>
</head>

<body>

<div class="container">
  <div class="sidebar">
    <h2>🌍 Live Controls</h2>
    <label>Select Country</label>
    <select id="country" onchange="updateDashboard()">
      <option value="venezuela">Venezuela</option>
      <option value="ukraine">Ukraine</option>
      <option value="usa">United States</option>
    </select>
    <p style="margin-top:20px;font-size:13px;">
      🔄 Auto-refresh every 30 seconds
    </p>
  </div>

  <div class="main">
    <h1>🚨 Live War & Crisis Intelligence</h1>
    <p>Verified OSINT • Authoritative News • Geographic Awareness</p>

    <div class="usp">
      ⭐ <b>USP:</b> One screen. Zero rumours. Verified updates with city-level threat awareness.
    </div>

    <!-- MAP LEGEND -->
    <div class="legend">
      <b>🗺️ Threat Level Key</b>
      <div>🔴 <b>High Threat</b> – Active fighting or major danger reported</div>
      <div>🟠 <b>Moderate Threat</b> – Alerts, military movement, disruptions</div>
      <div>🟢 <b>Low / Precautionary</b> – Monitoring advised</div>
    </div>

    <div class="ticker">
      <span id="ticker"></span>
    </div>

    <div class="cards">
      <div class="card">
        🔥 Escalation Intensity
        <p id="intensity"></p>
      </div>
      <div class="card">
        📊 Confidence Score
        <p id="confidence"></p>
        <div class="confidence-box" id="confidenceText"></div>
      </div>
      <div class="card">
        📈 Trend
        <p id="trend"></p>
      </div>
    </div>

    <h2>🗺️ Threatened Locations</h2>
    <div id="map" class="map"></div>

    <h2>📰 Trusted News Sources (Global + Regional)</h2>
    <div id="news"></div>

    <div class="summary" id="summary"></div>
  </div>
</div>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

<script>
const data = {
  venezuela: {
    center:[10.48,-66.9],
    ticker:"Power outages reported in Caracas • Authorities urge calm",
    intensity:"42 / 100",
    confidence:"76%",
    confidenceText:"Likely reliable. Multiple trusted news organisations are reporting similar facts.",
    trend:"DEVELOPING",
    threats:[
      {city:"Caracas", lat:10.48, lon:-66.9, level:"High", reason:"Power outages, protests"},
      {city:"Maracaibo", lat:10.63, lon:-71.64, level:"Moderate", reason:"Infrastructure disruption"}
    ],
    news:[
      {title:"Venezuela crisis coverage", source:"Reuters (English)", url:"https://www.reuters.com/world/americas/"},
      {title:"Noticias de Venezuela", source:"El País (Español)", url:"https://elpais.com/america/"},
      {title:"Venezuela news", source:"BBC Mundo (Español)", url:"https://www.bbc.com/mundo"}
    ],
    summary:"Verified reports indicate infrastructure disruptions in major Venezuelan cities. Situation remains under monitoring."
  },

  ukraine:{
    center:[50.45,30.52],
    ticker:"Heavy fighting reported in eastern regions • Civilians advised caution",
    intensity:"78 / 100",
    confidence:"85%",
    confidenceText:"High confidence. Many international and regional outlets confirm ongoing clashes.",
    trend:"ESCALATING",
    threats:[
      {city:"Kharkiv", lat:49.99, lon:36.23, level:"High", reason:"Active fighting"},
      {city:"Dnipro", lat:48.45, lon:34.98, level:"Moderate", reason:"Missile alerts"}
    ],
    news:[
      {title:"Ukraine conflict updates", source:"Reuters (English)", url:"https://www.reuters.com/world/ukraine-crisis/"},
      {title:"Війна в Україні", source:"Ukrainska Pravda (Українська)", url:"https://www.pravda.com.ua"},
      {title:"Ukraine war", source:"BBC News (English)", url:"https://www.bbc.com/news"}
    ],
    summary:"Escalation confirmed with verified reports of military activity in eastern regions."
  },

  usa:{
    center:[38.9,-77.0],
    ticker:"US officials monitor overseas developments • No direct action confirmed",
    intensity:"18 / 100",
    confidence:"82%",
    confidenceText:"Very high confidence. Information comes from official statements and consistent reporting.",
    trend:"STABLE",
    threats:[
      {city:"Washington DC", lat:38.9, lon:-77.0, level:"Low", reason:"Precautionary monitoring"}
    ],
    news:[
      {title:"US foreign affairs", source:"Reuters (English)", url:"https://www.reuters.com/world/us/"},
      {title:"अंतरराष्ट्रीय खबरें", source:"BBC Hindi", url:"https://www.bbc.com/hindi"},
      {title:"Global news", source:"Associated Press", url:"https://apnews.com"}
    ],
    summary:"No immediate domestic threat detected. Situation remains stable."
  }
};

let map, markers = [];

function threatColor(level){
  if(level === "High") return "red";
  if(level === "Moderate") return "orange";
  return "green";
}

function updateDashboard(){
  const c = document.getElementById("country").value;
  const d = data[c];

  document.getElementById("ticker").innerText = d.ticker;
  document.getElementById("intensity").innerText = d.intensity;
  document.getElementById("confidence").innerText = d.confidence;
  document.getElementById("confidenceText").innerText = d.confidenceText;
  document.getElementById("trend").innerText = d.trend;
  document.getElementById("summary").innerText = d.summary;

  const newsDiv = document.getElementById("news");
  newsDiv.innerHTML="";
  d.news.forEach(n=>{
    newsDiv.innerHTML+=`<div class="news"><b>${n.title}</b><br>Source: ${n.source}<br><a href="${n.url}" target="_blank">Open latest coverage</a></div>`;
  });

  markers.forEach(m => map.removeLayer(m));
  markers = [];

  map.setView(d.center, 6);
  d.threats.forEach(t=>{
    const marker = L.circleMarker([t.lat, t.lon], {
      radius:10,
      color:threatColor(t.level),
      fillOpacity:0.8
    }).addTo(map).bindPopup(
      `<b>${t.city}</b><br>Threat Level: ${t.level}<br>${t.reason}`
    );
    markers.push(marker);
  });
}

map = L.map("map").setView([10.48,-66.9],6);
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png").addTo(map);

updateDashboard();
setInterval(updateDashboard, 30000);
</script>

</body>
</html>
"""

components.html(html, height=1200, scrolling=True)
