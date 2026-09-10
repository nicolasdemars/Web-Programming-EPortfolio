const form = document.querySelector("#cv-form");
const preview = document.querySelector("#cv-preview");
const saveButton = document.querySelector("#save-cv");
const printButton = document.querySelector("#print-cv");
const status = document.querySelector("#draft-status");
const errors = document.querySelector("#draft-errors");
let previewTimer;
let draftIsValid = false;
let draftIsDirty = document.body.dataset.hasSavedCv !== "true";
if (!draftIsDirty) {
    draftIsValid = true;
    printButton.disabled = false;
}

function dateFrom(formData, yearName, monthName) {
    const year = formData.get(yearName);
    const month = formData.get(monthName);
    if (!year && !month) return null;
    return { year: Number(year), month: month ? Number(month) : null };
}

function draftFromForm() {
    const formData = new FormData(form);
    const id = formData.get("experience_id") || crypto.randomUUID();
    form.elements.experience_id.value = id;

    return {
        nom: formData.get("nom").trim(),
        prenom: formData.get("prenom").trim(),
        email: formData.get("email").trim(),
        telephone: formData.get("telephone").trim(),
        titre: formData.get("titre").trim(),
        resume: formData.getAll("resume").map((item) => item.trim()).filter(Boolean),
        experiences: {
            schema_version: 2,
            entries: [{
                id,
                kind: "structured",
                role: formData.get("experience_role").trim(),
                organization: formData.get("experience_organization").trim() || null,
                location: formData.get("experience_location").trim() || null,
                start: dateFrom(formData, "experience_start_year", "experience_start_month"),
                end: dateFrom(formData, "experience_end_year", "experience_end_month"),
                highlights: formData.get("experience_highlights").split("\n").map((item) => item.trim()).filter(Boolean),
            }],
        },
        formations: formData.getAll("formations").map((item) => item.trim()).filter(Boolean),
        competences: formData.getAll("competences").map((item) => item.trim()).filter(Boolean),
        langues: formData.getAll("langues").map((item) => item.trim()).filter(Boolean),
    };
}

function showErrors(payload) {
    errors.hidden = false;
    errors.textContent = payload.details?.map((detail) => `${detail.loc.join(".")}: ${detail.msg}`).join("; ") || "Le brouillon est invalide.";
    status.textContent = "Brouillon invalide — dernier apercu valide conserve.";
    draftIsValid = false;
    printButton.disabled = true;
}

async function requestPreview() {
    draftIsDirty = true;
    status.textContent = "Apercu en cours…";
    const response = await fetch("/preview-cv", {
        method: "POST",
        credentials: "same-origin",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(draftFromForm()),
    });
    const payload = response.headers.get("content-type")?.includes("application/json")
        ? await response.json()
        : await response.text();
    if (!response.ok) {
        showErrors(payload);
        return;
    }
    preview.innerHTML = payload;
    errors.hidden = true;
    draftIsValid = true;
    status.textContent = "Apercu valide — modifications non enregistrees.";
    printButton.disabled = true;
}

async function saveDraft() {
    const response = await fetch("/save-cv", {
        method: "POST",
        credentials: "same-origin",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(draftFromForm()),
    });
    const payload = response.headers.get("content-type")?.includes("application/json")
        ? await response.json()
        : await response.text();
    if (!response.ok) {
        showErrors(payload);
        return;
    }
    preview.innerHTML = payload;
    errors.hidden = true;
    draftIsValid = true;
    draftIsDirty = false;
    status.textContent = "CV enregistre.";
    printButton.disabled = false;
}

if (form) {
    form.addEventListener("input", () => {
        draftIsDirty = true;
        draftIsValid = false;
        printButton.disabled = true;
        clearTimeout(previewTimer);
        previewTimer = setTimeout(requestPreview, 350);
    });
    saveButton.addEventListener("click", saveDraft);
}

if (printButton) {
    printButton.addEventListener("click", () => {
        if (draftIsDirty || !draftIsValid) return;
        window.open("/export-cv", "_blank", "noopener");
    });
}
