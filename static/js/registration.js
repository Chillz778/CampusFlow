
const firstNameInput = document.getElementById("first_name");

if (firstNameInput) {
    firstNameInput.addEventListener("input", function () {
        this.value = this.value.toUpperCase();
    });
}
