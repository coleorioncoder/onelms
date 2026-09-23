var elsToCenter = document.getElementsByClassName("center-page")

function adjustCenteredEls(e) {
    for (var i = 0; i < elsToCenter.length; i++) {
        currEl = elsToCenter[i];
        parentEl = elsToCenter[i].parentElement
        elWidth = elsToCenter[i].clientWidth
        elHeight = elsToCenter[i].clientHeight
        elsToCenter[i].style.top = (window.innerHeight / 2) - (elHeight / 2) + "px"
        elsToCenter[i].style.left = (window.innerWidth / 2) - (elWidth / 2) + "px"
    }
}

window.addEventListener("load", adjustCenteredEls)
window.addEventListener("resize", adjustCenteredEls)
