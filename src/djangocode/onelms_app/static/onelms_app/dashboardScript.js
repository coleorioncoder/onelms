var addAssignmentBtn = document.getElementById("add-assignment-btn")
var addAssignmentTableRows = document.getElementsByClassName("add-assignment-table-row")
var addAssignmentCancelBtn = document.getElementById("add-assignment-cancel");
var lmsIntegrationsWidget = document.getElementById("lms-integrations")
var classesWidget = document.getElementById("classes")


window.addEventListener("load", function (e) {
    classesWidgetHeight = classesWidget.clientHeight;
    offsetTop = classesWidget.offsetTop;
    lmsIntegrationsWidget.style.top = offsetTop + classesWidgetHeight + "px";
    // addAssignmentTimezoneTag.value = Intl.DateTimeFormat().resolvedOptions().timeZone;
})

document.querySelectorAll("input.user-tz").forEach(el => {
    el.value = Intl.DateTimeFormat().resolvedOptions().timeZone;
    // let parentFormEl = el.parentElement
    // while (parentFormEl !== document.body && parentFormEl.tagName !== "FORM") {
    //     parentFormEl = parentFormEl.parentElement
    //     if (parentFormEl == document.body) {
    //         return;
    //     }
    // }
    // parentFormEl.addEventListener("")
})

// code adapted (copied almost entirely) from Google AI
document.querySelectorAll("time.utc-time").forEach(el => {
    if (el.getAttribute("datetime") == "None" || el.getAttribute("datetime") == "") {
        return;
    }
    let aware_dt = new Date(el.getAttribute("datetime"));
    el.textContent = aware_dt.toLocaleString(document.documentElement.lang || navigator.language || "en-US", {
        month: "long",
        day: "numeric",
        year: "numeric",
        hour: "numeric",
        minute: "numeric"
    })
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