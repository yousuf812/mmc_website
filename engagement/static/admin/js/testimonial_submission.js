
document.addEventListener("DOMContentLoaded", function () {

    const audience = document.getElementById("id_audience");
    const speakingAs = document.getElementById("id_speaking_as");

    function toggleField(name, visible) {
        const field = document.querySelector(
            `[data-field="${name}"]`
        );

        if (field) {
            field.style.display = visible ? "" : "none";
        }
    }

    function updateAudienceFields() {

        if (!audience) return;

        const selected = audience.value;

        // Audience-specific fields
        toggleField(
            "employee_relationship",
            selected === "employee"
        );

        toggleField(
            "supplier_services",
            selected === "supplier"
        );

        toggleField(
            "partner_engagement",
            selected === "partner"
        );

        toggleField(
            "donor_support",
            selected === "donor"
        );

        // Employees always speak as individuals.
        if (selected === "employee" && speakingAs) {
            speakingAs.value = "individual";
        }

        toggleField(
            "speaking_as",
            selected !== "employee"
        );

        updateSpeakingFields();
    }

    function updateSpeakingFields() {

        if (!speakingAs) return;

        const isOrganisation =
            speakingAs.value === "organisation";

        toggleField("organisation_name", isOrganisation);
        toggleField("organisation_type", isOrganisation);
        toggleField("organisation_authorised", isOrganisation);
    }

    if (audience) {
        audience.addEventListener(
            "change",
            updateAudienceFields
        );
    }

    if (speakingAs) {
        speakingAs.addEventListener(
            "change",
            updateSpeakingFields
        );
    }

    // Initial page load and validation-error reload
    updateAudienceFields();

});
