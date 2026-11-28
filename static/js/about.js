
// =================================
// CAMPUSFLOW - ABOUT PAGE JS
// =================================

document.addEventListener("DOMContentLoaded", () => {

    // 1. SELECT ALL FAQ ITEMS

    const faqItems = document.querySelectorAll(".faq-item");


    // 2. ADD CLICK EVENT TO EACH QUESTION

    faqItems.forEach(item => {

        const question = item.querySelector(".faq-question");

        question.addEventListener("click", () => {

            // Check whether this question is already open
            const isOpen = item.classList.contains("open");


            // Close all other questions
            faqItems.forEach(faq => {
                faq.classList.remove("open");
            });


            // Open the clicked question if it was previously closed
            if (!isOpen) {
                item.classList.add("open");
            }

        });

    });


    // 3. REVEAL SECTIONS WHEN THEY ENTER THE SCREEN

    const sections = document.querySelectorAll(
        ".about-info-section, .feature-card, .spotlight-card, .faq-item"
    );

    if ("IntersectionObserver" in window) {

        const observer = new IntersectionObserver((entries) => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    entry.target.classList.add("visible");

                    observer.unobserve(entry.target);

                }

            });

        }, {
            threshold: 0.12
        });


        sections.forEach(section => {

            section.classList.add("reveal");

            observer.observe(section);

        });

    }

});
