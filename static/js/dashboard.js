
// ========================================
// LINUX SERVER MONITORING DASHBOARD V2.0
// LIVE + HISTORICAL GRAPH MODES
// ========================================

// Configuration
const maxDataPoints = 20;
const refreshInterval = 3000;

// Mode management
let currentMode = "live";
let liveInterval = null;
let historyRequestId = 0;

// Shared chart data
const labels = [];
const cpuHistory = [];
const ramHistory = [];
const uploadHistory = [];
const downloadHistory = [];

// ========================================
// COMMON CHART OPTIONS
// ========================================

function getChartOptions(yAxisTitle, yMin = undefined, yMax = undefined) {
    return {
        responsive: true,
        animation: false,
        scales: {
            x: {
                title: {
                    display: true,
                    text: "Date & Time"
                },
                ticks: {
                    autoSkip: false,
                    maxRotation: 45,
                    minRotation: 45
                }
            },
            y: {
                title: {
                    display: true,
                    text: yAxisTitle
                },
                min: yMin,
                max: yMax
            }
        }
    };
}

// ========================================
// CPU CHART
// ========================================

const cpuChart = new Chart(document.getElementById("cpuChart"), {
    type: "line",
    data: {
        labels: labels,
        datasets: [{
            label: "CPU Usage (%)",
            data: cpuHistory,
            borderColor: "#38bdf8",
            borderWidth: 1.5,
            pointRadius: 1.5,
            pointHoverRadius: 3,
            tension: 0.3
        }]
    },
    options: getChartOptions("CPU Usage (%)", 0, 100)
});

// ========================================
// RAM CHART
// ========================================

const ramChart = new Chart(document.getElementById("ramChart"), {
    type: "line",
    data: {
        labels: labels,
        datasets: [{
            label: "RAM Usage (%)",
            data: ramHistory,
            borderColor: "#a78bfa",
            borderWidth: 1.5,
            pointRadius: 1.5,
            pointHoverRadius: 3,
            tension: 0.3
        }]
    },
    options: getChartOptions("RAM Usage (%)")
});

// ========================================
// NETWORK CHART
// ========================================

const networkChart = new Chart(document.getElementById("networkChart"), {
    type: "line",
    data: {
        labels: labels,
        datasets: [
            {
                label: "Upload (KB/s)",
                data: uploadHistory,
                borderColor: "#22c55e",
                borderWidth: 1.5,
                pointRadius: 1.5,
                pointHoverRadius: 3,
                tension: 0.3
            },
            {
                label: "Download (KB/s)",
                data: downloadHistory,
                borderColor: "#f97316",
                borderWidth: 1.5,
                pointRadius: 1.5,
                pointHoverRadius: 3,
                tension: 0.3
            }
        ]
    },
    options: getChartOptions("Network Speed (KB/s)")
});

// ========================================
// CLEAR ALL GRAPH DATA
// ========================================

function clearChartData() {
    labels.length = 0;
    cpuHistory.length = 0;
    ramHistory.length = 0;
    uploadHistory.length = 0;
    downloadHistory.length = 0;

    updateCharts();
}

// ========================================
// UPDATE ALL CHARTS
// ========================================

function updateCharts() {
    cpuChart.update();
    ramChart.update();
    networkChart.update();
}

// ========================================
// SELECTED BUTTON
// ========================================

function updateActiveButton(mode) {
    document.querySelectorAll(".history-filters button").forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.mode === mode
        );
    });
}

// ========================================
// SAMPLE HISTORICAL RECORDS
// MAXIMUM 20 POINTS ACROSS FULL PERIOD
// ========================================

function sampleHistory(records) {
    if (records.length <= maxDataPoints) {
        return records;
    }

    const sampledRecords = [];
    const lastIndex = records.length - 1;

    for (let i = 0; i < maxDataPoints; i++) {
        const index = Math.round(
            i * lastIndex / (maxDataPoints - 1)
        );

        sampledRecords.push(records[index]);
    }

    return sampledRecords;
}

// ========================================
// LOAD HISTORICAL DATA
// ========================================

async function loadHistory(hours = 1) {

    // Stop LIVE mode
    if (liveInterval !== null) {
        clearInterval(liveInterval);
        liveInterval = null;
    }

    currentMode = `history-${hours}`;

    // Prevent older requests from overwriting newer selections
    const requestId = ++historyRequestId;

    updateActiveButton(currentMode);
    clearChartData();

    try {
        const response = await fetch(`/api/history?hours=${hours}`);

        if (!response.ok) {
            throw new Error("Failed to load historical data");
        }

        const records = await response.json();

        // Ignore outdated request
        if (
            requestId !== historyRequestId ||
            currentMode !== `history-${hours}`
        ) {
            return;
        }

        // Select maximum 20 points across the full time window
        const selectedRecords = sampleHistory(records);

        selectedRecords.forEach(record => {

            labels.push(
                new Date(record.timestamp + " UTC").toLocaleString()
            );

            cpuHistory.push(record.cpu_usage);
            ramHistory.push(record.ram_usage);
            uploadHistory.push(record.upload_speed);
            downloadHistory.push(record.download_speed);

        });

        updateCharts();

        console.log(
            `Historical mode: Last ${hours} hours | Records: ${records.length} | Displayed: ${selectedRecords.length}`
        );

    } catch (error) {

        if (requestId === historyRequestId) {
            console.error("History Error:", error);
        }
    }
}

// ========================================
// UPDATE LIVE DASHBOARD
// ========================================

async function updateDashboard() {

    if (currentMode !== "live") {
        return;
    }

    try {
        const response = await fetch("/api/metrics");

        if (!response.ok) {
            throw new Error("Failed to fetch server metrics");
        }

        const data = await response.json();

        // Do not add live data after switching to history
        if (currentMode !== "live") {
            return;
        }

        // Last Updated
        document.getElementById("last-updated").textContent =
            new Date().toLocaleString();

        // Hardware Information
        document.getElementById("cpu-cores").textContent = data.cpu_cores;
        document.getElementById("total-ram").textContent = data.total_ram;
        document.getElementById("total-disk").textContent = data.total_disk;

        // Network Information
        document.getElementById("network-sent").textContent = data.network_sent;
        document.getElementById("network-received").textContent = data.network_received;
        document.getElementById("upload-speed").textContent = data.upload_speed;
        document.getElementById("download-speed").textContent = data.download_speed;

        // Uptime
        const uptime = data.uptime_seconds;

        const days = Math.floor(uptime / 86400);
        const hours = Math.floor((uptime % 86400) / 3600);
        const minutes = Math.floor((uptime % 3600) / 60);

        document.getElementById("uptime").textContent =
            `${days}d ${hours}h ${minutes}m`;

        // Server Information
        document.getElementById("hostname").textContent = data.hostname;
        document.getElementById("os").textContent = data.os;

        // Metric Cards
        document.getElementById("cpu").textContent = data.cpu_usage;
        document.getElementById("ram").textContent = data.ram_usage;
        document.getElementById("ram-available").textContent = data.ram_available;
        document.getElementById("disk").textContent = data.disk_usage;

        // Progress Bar Values
        document.getElementById("cpu-value").textContent = data.cpu_usage + "%";
        document.getElementById("ram-value").textContent = data.ram_usage + "%";
        document.getElementById("disk-value").textContent = data.disk_usage + "%";

        // Progress Bar Widths
        document.getElementById("cpu-bar").style.width =
            Math.min(100, Math.max(0, data.cpu_usage)) + "%";

        document.getElementById("ram-bar").style.width =
            Math.min(100, Math.max(0, data.ram_usage)) + "%";

        document.getElementById("disk-bar").style.width =
            Math.min(100, Math.max(0, data.disk_usage)) + "%";

        // Add LIVE readings only
        labels.push(new Date().toLocaleString());

        cpuHistory.push(data.cpu_usage);
        ramHistory.push(data.ram_usage);
        uploadHistory.push(data.upload_speed);
        downloadHistory.push(data.download_speed);

        // Keep only latest 20 live readings
        if (labels.length > maxDataPoints) {
            labels.shift();
            cpuHistory.shift();
            ramHistory.shift();
            uploadHistory.shift();
            downloadHistory.shift();
        }

        updateCharts();

        document.getElementById("status").textContent =
            "● Server Connected";

    } catch (error) {

        if (currentMode === "live") {
            document.getElementById("status").textContent =
                "● Server Connection Failed";
        }

        console.error("Dashboard Error:", error);
    }
}

// ========================================
// START LIVE MODE
// ========================================

async function startLiveMode() {

    // Stop any existing interval
    if (liveInterval !== null) {
        clearInterval(liveInterval);
        liveInterval = null;
    }

    // Invalidate pending historical requests
    historyRequestId++;

    currentMode = "live";

    updateActiveButton("live");

    // Remove historical data
    clearChartData();

    // Fetch first LIVE reading
    await updateDashboard();

    // Start one 3-second interval
    if (currentMode === "live" && liveInterval === null) {

        liveInterval = setInterval(
            updateDashboard,
            refreshInterval
        );
    }

    console.log("LIVE mode activated");
}

// ========================================
// INITIALIZE DASHBOARD
// ========================================

async function initializeDashboard() {
    await startLiveMode();
}

initializeDashboard();
