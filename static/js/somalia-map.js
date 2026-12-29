
document.addEventListener("DOMContentLoaded", function () {

    const mapElement = document.getElementById("somalia-map");

    if (!mapElement || typeof L === "undefined") return;

    // =====================================
    // CONFIGURATION
    // =====================================

    const DATA_URLS = {
        country: "/static/data/somalia_admin0.geojson",
        regions: "/static/data/somalia_admin1.geojson",
        districts: "/static/data/somalia_admin2.geojson"
    };

    const CSV_URL = mapElement.dataset.csvUrl;

    const NAVY = "#11284b";
    const ORANGE = "#c85a32";

    // =====================================
    // INITIALIZE MAP
    // =====================================

    const map = L.map("somalia-map", {
        zoomControl: true,
        scrollWheelZoom: false
    }).setView([5, 46], 5);

    

    // =====================================
    // BOUNDARY STYLES
    // =====================================

    const boundaryStyles = {

        country: {
            color: NAVY,
            weight: 3,
            fillColor: "#d5e1d4",
            fillOpacity: 0.12
        },

        regions: {
            color: "#66836f",
            weight: 1.8,
            fillColor: "#c9d9c9",
            fillOpacity: 0.12
        },

        districts: {
            color: "#a5b5a6",
            weight: 0.8,
            fillColor: "#e3eadf",
            fillOpacity: 0.08
        }

    };

    // =====================================
    // LOAD GEOJSON FILE
    // =====================================

    async function fetchGeoJSON(url) {

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error(`GeoJSON loading failed: ${url}`);
        }

        return await response.json();

    }

    // =====================================
    // CREATE BOUNDARY LAYERS
    // =====================================

    async function loadBoundaries() {

        const [countryData, regionData, districtData] =
            await Promise.all([

                fetchGeoJSON(DATA_URLS.country),
                fetchGeoJSON(DATA_URLS.regions),
                fetchGeoJSON(DATA_URLS.districts)

            ]);

        // Country boundary
        const countryLayer = L.geoJSON(countryData, {

            style: boundaryStyles.country,

            onEachFeature: function (feature, layer) {

                const name = feature.properties.adm0_name;

                layer.bindTooltip(name || "Somalia");

            }

        }).addTo(map);

        // Region boundaries
        const regionLayer = L.geoJSON(regionData, {

            style: boundaryStyles.regions,

            onEachFeature: function (feature, layer) {

                const name = feature.properties.adm1_name;

                layer.bindTooltip(name || "Region");

                layer.bindPopup(
                    `<strong>${name || "Region"}</strong>`
                );

                layer.on({

                    mouseover: function (e) {
                        e.target.setStyle({
                            weight: 3,
                            color: NAVY,
                            fillOpacity: 0.25
                        });
                    },

                    mouseout: function (e) {
                        regionLayer.resetStyle(e.target);
                    }

                });

            }

        }).addTo(map);

        // District boundaries
        const districtLayer = L.geoJSON(districtData, {

            style: boundaryStyles.districts,

            onEachFeature: function (feature, layer) {

                const district = feature.properties.adm2_name;

                const region = feature.properties.adm1_name;

                layer.bindTooltip(district || "District");

                layer.bindPopup(`
                    <div style="min-width:150px">
                        <strong style="color:${NAVY}">
                            ${district || "District"}
                        </strong>
                        <p style="margin-top:5px;color:#64748b">
                            Region: ${region || "N/A"}
                        </p>
                    </div>
                `);

            }

        });

        // Layer visibility control
        const overlayMaps = {

            "Region Boundaries": regionLayer,

            "District Boundaries": districtLayer

        };

        L.control.layers(
            null,
            overlayMaps,
            {
                collapsed: false,
                position: "topright"
            }
        ).addTo(map);

        // Initial view
        map.fitBounds(countryLayer.getBounds(), {
            padding: [15, 15]
        });

        console.log("Somalia boundaries loaded successfully.");

        return {
            countryLayer,
            regionLayer,
            districtLayer
        };

    }

    // =====================================
    // CUSTOM MARKERS
    // =====================================

    function createMarkerIcon(category) {

        const isMain = String(category || "")
            .toLowerCase()
            .includes("main");

        const color = isMain ? NAVY : ORANGE;

        return L.divIcon({

            className: "mmc-map-marker",

            html: `
                <div style="
                    width:18px;
                    height:18px;
                    background:${color};
                    border:3px solid white;
                    border-radius:50%;
                    box-shadow:0 2px 7px rgba(0,0,0,.4);
                "></div>
            `,

            iconSize: [18, 18],

            iconAnchor: [9, 9]

        });

    }

    // =====================================
    // SAFE POPUP
    // =====================================

    function createPopup(location) {

        const container = document.createElement("div");

        const title = document.createElement("h3");

        title.textContent = location.name;

        title.style.cssText =
            `font-size:16px;font-weight:700;color:${NAVY};`;

        container.appendChild(title);

        [
            ["Region", location.region],
            ["Category", location.category],
            ["Description", location.description]
        ].forEach(([label, value]) => {

            if (!value) return;

            const p = document.createElement("p");

            p.textContent = `${label}: ${value}`;

            p.style.cssText =
                "font-size:12px;color:#475569;margin-top:5px;";

            container.appendChild(p);

        });

        return container;

    }

    // =====================================
    // LOAD GOOGLE SHEETS CSV
    // =====================================

    async function loadProjectLocations() {

        if (
            !CSV_URL ||
            CSV_URL.includes("YOUR_PUBLISHED")
        ) {
            console.warn("Google Sheets CSV URL is not configured.");
            return [];
        }

        return new Promise((resolve, reject) => {

            Papa.parse(CSV_URL, {

                download: true,

                header: true,

                skipEmptyLines: true,

                transformHeader: header =>
                    header.trim().toLowerCase(),

                complete: results => {

                    if (results.errors.length) {
                        console.warn("CSV warnings:", results.errors);
                    }

                    resolve(results.data);

                },

                error: reject

            });

        });

    }

    // =====================================
    // DISPLAY PROJECT LOCATIONS
    // =====================================

    async function displayMarkers() {

        const locations = await loadProjectLocations();

        const markerGroup = L.featureGroup();

        locations.forEach(location => {

            const name = (location.name || "").trim();

            const lat = Number(location.latitude);

            const lng = Number(location.longitude);

            if (
                !name ||
                !Number.isFinite(lat) ||
                !Number.isFinite(lng) ||
                Math.abs(lat) > 90 ||
                Math.abs(lng) > 180
            ) return;

            const marker = L.marker(
                [lat, lng],
                {
                    icon: createMarkerIcon(location.category),
                    title: name
                }
            );

            marker.bindPopup(createPopup(location));

            marker.bindTooltip(name);

            marker.addTo(markerGroup);

        });

        markerGroup.addTo(map);

        if (markerGroup.getLayers().length) {

            map.fitBounds(markerGroup.getBounds(), {
                padding: [30, 30],
                maxZoom: 8
            });

        }

        console.log(
            `${markerGroup.getLayers().length} project markers loaded.`
        );

    }

    // =====================================
    // START APPLICATION
    // =====================================

    async function initializeMap() {

        try {

            await loadBoundaries();

            await displayMarkers();

        } catch (error) {

            console.error("MMC Somalia Map Error:", error);

        } finally {

            setTimeout(() => {
                map.invalidateSize();
            }, 300);

        }

    }

    initializeMap();

});
