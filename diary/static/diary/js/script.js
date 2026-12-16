document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.querySelector(".mobile-nav-toggle");
    const navigation = document.querySelector("#primary-nav");

    if (toggle && navigation) {
        toggle.addEventListener("click", () => {
            const isExpanded = toggle.getAttribute("aria-expanded") === "true";
            toggle.setAttribute("aria-expanded", String(!isExpanded));
            navigation.classList.toggle("is-open", !isExpanded);
        });

        navigation.querySelectorAll("a").forEach((link) => {
            link.addEventListener("click", () => {
                toggle.setAttribute("aria-expanded", "false");
                navigation.classList.remove("is-open");
            });
        });
    }

    document.querySelectorAll(".message-dismiss").forEach((button) => {
        button.addEventListener("click", () => {
            const message = button.closest(".message");
            if (message) {
                message.remove();
            }
        });
    });
});
