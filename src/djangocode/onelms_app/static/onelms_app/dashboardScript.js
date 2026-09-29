var addAssignmentBtn = document.getElementById("add-assignment-btn")
var addAssignmentTableRows = document.getElementsByClassName("add-assignment-table-row")



function onAddAssignment(e) {
    for (var i = 0; i < addAssignmentTableRows.length; i ++) {
        currRow = addAssignmentTableRows[i]
        currRow.style.display = "table-row";
    }
}

addAssignmentBtn.addEventListener("click", onAddAssignment)