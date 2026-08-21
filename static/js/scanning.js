// ==============================
// AI Resume Scanner Animation
// ==============================

const percentText = document.getElementById("percent");
const progressBar = document.getElementById("progressBar");
const progressCircle = document.getElementById("progressCircle");
const statusText = document.getElementById("statusText");

// Circle settings
const radius = 100;
const circumference = 2 * Math.PI * radius;

progressCircle.style.strokeDasharray = circumference;
progressCircle.style.strokeDashoffset = circumference;

// Status messages
const statusMessages = [
    "Initializing AI Engine...",
    "Reading Resume...",
    "Extracting Text...",
    "Analyzing Skills...",
    "Matching Job Description...",
    "Checking ATS Compatibility...",
    "Calculating Resume Score...",
    "Generating Suggestions...",
    "Preparing Final Report..."
];

let progress = 0;
let messageIndex = 0;

// Update status every 12%
function updateStatus(value) {
    const index = Math.min(
        Math.floor(value / 12),
        statusMessages.length - 1
    );

    if (index !== messageIndex) {
        messageIndex = index;
        statusText.style.opacity = "0";

        setTimeout(() => {
            statusText.innerText = statusMessages[index];
            statusText.style.opacity = "1";
        }, 250);
    }
}

// Update circular progress
function updateCircle(value) {

    const offset =
        circumference - (value / 100) * circumference;

    progressCircle.style.strokeDashoffset = offset;
}

// Main Animation
const animation = setInterval(() => {

    progress++;

    percentText.innerText = progress + "%";

    progressBar.style.width = progress + "%";

    updateCircle(progress);

    updateStatus(progress);

    if (progress >= 100) {

        clearInterval(animation);

        statusText.innerHTML =
            "✔ Scan Completed Successfully";

        setTimeout(() => {

            window.location.href = resultURL;

        }, 1200);

    }

}, 45);

// ==============================
// Floating percentage effect
// ==============================

setInterval(() => {

    percentText.animate(
        [
            {
                transform: "scale(1)"
            },
            {
                transform: "scale(1.08)"
            },
            {
                transform: "scale(1)"
            }
        ],
        {
            duration: 700
        }
    );

}, 700);

// ==============================
// Status fade animation
// ==============================

statusText.style.transition =
    "all .4s ease";

// ==============================
// Scanner glow effect
// ==============================

setInterval(() => {

    progressCircle.style.filter =
        "drop-shadow(0 0 12px cyan)";

    setTimeout(() => {

        progressCircle.style.filter =
            "drop-shadow(0 0 22px #00ff99)";

    }, 300);

}, 600);