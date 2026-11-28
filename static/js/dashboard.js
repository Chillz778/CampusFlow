
// ==============================
// CAMPUSFLOW - DASHBOARD JS
// ==============================

document.addEventListener("DOMContentLoaded", () => {

    // 1. SELECT STUDENT CARDS
    const studentCards = document.querySelectorAll(".student-card");


    // 2. ANIMATE STUDENT CARDS
    studentCards.forEach((card, index) => {

        card.style.opacity = "0";
        card.style.transform = "translateY(20px)";

        setTimeout(() => {

            card.style.transition =
                "opacity 0.5s ease, transform 0.5s ease";

            card.style.opacity = "1";
            card.style.transform = "translateY(0)";

        }, index * 120);

    });


    // 3. ANIMATE PERFORMANCE BARS
    const progressBars = document.querySelectorAll(".progress-fill");

    progressBars.forEach(bar => {

        const score = Number(bar.dataset.score);

        setTimeout(() => {

            bar.style.width = score + "%";

        }, 400);

    });


    // 4. HIDE EMPTY SEARCH ELEMENTS IF PRESENT
    const emptyMessage = document.getElementById("emptyMessage");

    if (emptyMessage) {
        emptyMessage.style.display = "none";
    }

});
