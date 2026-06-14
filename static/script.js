function enableEdit(id) {
    const note = document.getElementById("note" + id);

    note.removeAttribute("readonly");
    note.focus();

    note.setSelectionRange(
        note.value.length,
        note.value.length
    );
}