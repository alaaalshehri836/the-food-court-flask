
document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");
    const nameInput = document.querySelector("input[type='text']");
    const restaurantInput = document.querySelectorAll("input[type='text']")[1];
    const ratingInput = document.querySelector("input[type='number']");
    const commentInput = document.querySelector("textarea");

    form.addEventListener("submit", function (e) {

        if (nameInput.value.trim() === "") {
            alert("Please enter your name");
            e.preventDefault();
        }

        if (restaurantInput.value.trim() === "") {
            alert("Please enter the restaurant name");
            e.preventDefault();
        }

        if (ratingInput.value < 1 || ratingInput.value > 5) {
            alert("Rating must be between 1 and 5");
            e.preventDefault();
        }

        if (commentInput.value.trim().length < 10) {
            alert("Comment must be at least 10 characters");
            e.preventDefault();
        }
    });
});
