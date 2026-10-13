var addAssignmentBtn = document.getElementById("add-assignment-btn")
var addAssignmentTableRows = document.getElementsByClassName("add-assignment-table-row")
var addAssignmentCancelBtn = document.getElementById("add-assignment-cancel");
var lmsIntegrationsWidget = document.getElementById("lms-integrations")
var classesWidget = document.getElementById("classes")


window.addEventListener("load", function (e) {
    classesWidgetHeight = classesWidget.clientHeight;
    offsetTop = classesWidget.offsetTop;
    lmsIntegrationsWidget.style.top = offsetTop + classesWidgetHeight + "px";
})


function onAddAssignment(e) {
    for (let i = 0; i < addAssignmentTableRows.length; i ++) {
        let currRow = addAssignmentTableRows[i]
        currRow.style.display = "table-row";
    }
}

addAssignmentCancelBtn.addEventListener("click", (e) => {
    for (let i = 0; i < addAssignmentTableRows.length; i++) {
        let currRow = addAssignmentTableRows[i]
        let currChildren = currRow.children;
        for (let j = 0; j < currChildren.length; j++) {
            let currChild = currChildren[j]
            let currGrandchildren = currChild.children
            for (let k = 0; k < currGrandchildren.length; k ++) {
                let currGrandchild = currGrandchildren[k]
                if (currGrandchild.value !== "" && currGrandchild.tagName === "INPUT") {
                    currGrandchild.value = "";
                    console.log("clearing value for element "+currGrandchild)
                }
            }
        }
        currRow.style.display = "none";
    }
})

addAssignmentBtn.addEventListener("click", onAddAssignment)