const savedTheme = localStorage.getItem("resolve-theme") || "light";

document.documentElement.setAttribute("data-theme", savedTheme);

const themeToggle = document.getElementById("themeToggle");

function updateThemeIcon(theme) {
    if (themeToggle) {
        themeToggle.textContent = theme === "dark" ? "☀️" : "🌙";
    }
}

updateThemeIcon(savedTheme);

if (themeToggle) {
    themeToggle.addEventListener("click", function () {

        const currentTheme = document.documentElement.getAttribute("data-theme");

        const newTheme = currentTheme === "dark" ? "light" : "dark";

        document.documentElement.setAttribute("data-theme", newTheme);

        localStorage.setItem("resolve-theme", newTheme);

        updateThemeIcon(newTheme);

        document.dispatchEvent(new Event("themeChanged"));
    });
}