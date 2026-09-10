# Render Draft Previews without saving

Preview and Save use separate server operations. After a short debounce, the browser sends the Draft to a Preview endpoint that validates it and renders the existing Jinja presentation without persistence or duplicated browser-side rendering. A valid response replaces the Preview; an invalid response associates errors with the relevant entries while retaining the last valid Preview and marking it as unsaved. Save remains explicit and atomic, and Export is unavailable while the Draft is dirty or invalid.
