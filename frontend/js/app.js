// Global Application State
const API_BASE = "http://127.0.0.1:8000/api";

// Generate or retrieve session ID
function getSessionId() {
    let sid = localStorage.getItem("trackmate_session_id");
    if (!sid) {
        sid = "session_" + Math.random().toString(36).substring(2, 9);
        localStorage.setItem("trackmate_session_id", sid);
    }
    return sid;
}

const CURRENT_SESSION_ID = getSessionId();

// Helper to update XP & Streak in UI
function updateMetricsUI(xp, streak, currentTopic) {
    if (xp !== undefined) {
        document.getElementById("xp-val").innerText = `${xp} XP`;
    }
    if (streak !== undefined) {
        document.getElementById("streak-val").innerText = `${streak} Hari`;
    }
    if (currentTopic !== undefined) {
        document.getElementById("current-topic-display").innerText = currentTopic;
    }
}

// Fetch Initial User Progress
async function loadInitialProgress() {
    try {
        const res = await fetch(`${API_BASE}/curriculum/progress/${CURRENT_SESSION_ID}`);
        if (res.ok) {
            const data = await res.json();
            updateMetricsUI(data.xp, data.streak_days, data.current_topic);
        }
    } catch (err) {
        console.warn("Could not load initial progress backend endpoint:", err);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    loadInitialProgress();
});
