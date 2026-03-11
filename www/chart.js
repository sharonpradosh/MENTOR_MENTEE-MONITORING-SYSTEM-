const subjects = {};
const seriesSet = new Set();

performanceData.forEach(row => {

    seriesSet.add(row.series);

    if (!subjects[row.subject]) {
        subjects[row.subject] = {};
    }

    subjects[row.subject][row.series] = row.mark;

});

const seriesLabels = Array.from(seriesSet).sort();

const datasets = Object.keys(subjects).map(subject => {

    return {
        label: subject,
        data: seriesLabels.map(series => subjects[subject][series] || 0),
        tension: 0.4,
        fill: false
    };

});
