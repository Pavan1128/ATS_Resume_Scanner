// =========================================
// ATS RESULT ANIMATION
// =========================================

const scoreElement = document.getElementById("scoreCounter");
const circle = document.getElementById("scoreCircle");

const radius = 80;
const circumference = 2 * Math.PI * radius;

circle.style.strokeDasharray = circumference;
circle.style.strokeDashoffset = circumference;

let current = 0;
const target = ATS_SCORE;

function animateScore() {

    const timer = setInterval(() => {

        if (current >= target) {

            clearInterval(timer);

            return;

        }

        current++;

        scoreElement.innerHTML = current + "%";

        const offset =
            circumference -
            (current / 100) * circumference;

        circle.style.strokeDashoffset = offset;

        if (current >= 80) {

            circle.style.stroke = "#00ff99";

        }

        else if (current >= 60) {

            circle.style.stroke = "#ffc107";

        }

        else {

            circle.style.stroke = "#ff4d6d";

        }

    }, 20);

}

animateScore();


// =========================================
// Card Animation
// =========================================

const cards = document.querySelectorAll(".glass-card");

cards.forEach((card, index) => {

    card.style.opacity = "0";

    card.style.transform = "translateY(40px)";

    setTimeout(() => {

        card.style.transition = ".8s ease";

        card.style.opacity = "1";

        card.style.transform = "translateY(0px)";

    }, index * 250);

});


// =========================================
// Statistics Animation
// =========================================

const statCards = document.querySelectorAll(".stat-card");

statCards.forEach((card, index) => {

    card.animate(

        [

            {

                transform: "translateY(25px)",

                opacity: 0

            },

            {

                transform: "translateY(0)",

                opacity: 1

            }

        ],

        {

            duration: 900,

            delay: index * 250,

            fill: "forwards"

        }

    );

});


// =========================================
// Hover Glow
// =========================================

document.querySelectorAll(".glass-card").forEach(card => {

    card.addEventListener("mousemove", () => {

        card.style.boxShadow =
            "0 20px 45px rgba(0,212,255,.25)";

    });

    card.addEventListener("mouseleave", () => {

        card.style.boxShadow =
            "0 15px 40px rgba(0,0,0,.35)";

    });

});


// =========================================
// Button Ripple
// =========================================

document.querySelectorAll(".btn").forEach(button => {

    button.addEventListener("mouseenter", () => {

        button.style.transform = "scale(1.05)";

    });

    button.addEventListener("mouseleave", () => {

        button.style.transform = "scale(1)";

    });

});


// =========================================
// Floating Score
// =========================================

setInterval(() => {

    scoreElement.animate(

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

}, 1200);


// =========================================
// Page Loaded
// =========================================

window.addEventListener("load", () => {

    document.body.style.opacity = "1";

});