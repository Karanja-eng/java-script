import * as d3 from "d3"

function drawContours(gridLat, gridLon, gridElevation){
    const contour = d3.contours()
        .size([gridLat.length, gridLon.length])
        .threshholds(d3.ange(0, 100, 10)) //contour intervals
        (gridElevation.flat())

    d3.select("#contourCanvas")
        .selectAll("path")
        .data(contour)
        .enter()
        .append("path")
        .attr("d", d3.getPath())
        .attr("fill", "none")
        .attr("strke", "black")
}