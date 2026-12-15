
document.addEventListener("DOMContentLoaded", function () {

    const audience = document.getElementById("id_audience");
    const speakingAs = document.getElementById("id_speaking_as");

    function toggleField(name, visible) {
        const field = document.getElementById("id_" + name);
        if (!field) return;

        const row = field.closest(".form-row");
        if (row) {
            row.style.display = visible ? "" : "none";
        }
    }

    function updateAudienceFields() {
        if (!audience) return;

        const selected = audience.value;

        toggleField("employee_relationship", selected === "employee");
        toggleField("supplier_services", selected === "supplier");
        toggleField("partner_engagement", selected === "partner");
        toggleField("donor_support", selected === "donor");

        if (selected === "employee" && speakingAs) {
            speakingAs.value = "individual";
        }

        toggleField("speaking_as", selected !== "employee");

        updateSpeakingFields();
    }

    function updateSpeakingFields() {
        if (!speakingAs) return;

        const organisation = speakingAs.value === "organisation";

        toggleField("organisation_name", organisation);
        toggleField("organisation_type", organisation);
        toggleField("organisation_authorised", organisation);
    }

    if (audience) {
        audience.addEventListener("change", updateAudienceFields);
    }

    if (speakingAs) {
        speakingAs.addEventListener("change", updateSpeakingFields);
    }

    updateAudienceFields();

});
