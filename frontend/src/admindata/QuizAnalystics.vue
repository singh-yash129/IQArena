<template>
    <div>
        <!-- Stats Cards -->
        <div id="card" style="justify-content: space-between;flex-wrap: wrap;padding: 30px;">
            <div class="stat-card">
                <h6><strong>Total Quizes</strong></h6>
                <h5>{{ inf.total }}
                    <span class="stat-change" style="color: skyblue;border-color: skyblue;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ inf.totalChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i style="color: skyblue" class="fa-brands fa-quinscape"></i>
                </div>
            </div>
            <div class="stat-card">
                <h6><strong>Total Active Quizes</strong></h6>
                <h5>{{ inf.active }}
                    <span class="stat-change" style="border-color: green;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ inf.activeChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i class="fa-brands fa-quinscape"></i>
                </div>
            </div>
            <div class="stat-card">
                <h6><strong>Total Upcoming</strong></h6>
                <h5>{{ inf.upcoming }}
                    <span class="stat-change" style="color: orange;border-color: orange;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ inf.upcomingChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i style="color: orange" class="fa-brands fa-quinscape"></i>
                </div>
            </div>
            <div class="stat-card">
                <h6><strong>Total Questions</strong></h6>
                <h5>{{ inf.question }}
                    <span class="stat-change" style="color: red;border-color: red;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ inf.questionChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i style="color: red;" class="fa-brands fa-quinscape"></i>
                </div>
            </div>
        </div>

        <!-- Graphs -->
        <div id="card" style="display: block;">
            <h5>Analysis</h5>
            <div id="grap" style="display: flex;align-items: center;gap: 10px;">
                <canvas id="quizCategory" style="border-right: 1px solid grey"></canvas>
                <canvas id="premiumFree"></canvas>
            </div>
        </div>

        <!-- Quiz Table -->
        <div id="card" style="justify-content: space-between;flex-direction: column;display:block">
            <div id="inrow">
                <div style="display: flex;align-items: center;gap: 5px;">
                    <label for="Quiz">
                        <h5>Quiz Analysis</h5>
                    </label>
                    <select v-model="quizFilter" @change="filterQuizTable" name="quiz" id="quiz" style="padding: 10px 15px;border-radius: 10px;">
                        <option value="all">All</option>
                        <option value="active">Active</option>
                        <option value="inactive">Inactive</option>
                        <option value="attempted">Attempted</option>
                        <option value="not-attempted">Not Attempted</option>
                        <option value="premium">Premium</option>
                        <option value="free">Free</option>
                    </select>
                </div>
                <div id="btns" style="display: flex;align-items: center;gap: 5px;">
                    <button class="btn btn-light" @click="exportQuizTable('csv')">Export as <i class="fa-solid fa-file-csv"></i></button>
                    <button class="btn btn-light" @click="exportQuizTable('pdf')">Export as <i class="fa-solid fa-file-pdf"></i></button>
                </div>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Quiz Id </th>
                        <th>Quiz Name</th>
                        <th>Num. of Ques.</th>
                        <th>Visters Count</th>
                        <th>Not Visited</th>
                        <th>Time</th>
                        <th>Date of Generating</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="quiz in filteredQuizTable" :key="quiz.id">
                        <td>{{ quiz.id }}</td>
                        <td>{{ quiz.name }}</td>
                        <td>{{ quiz.numQuestions }}</td>
                        <td>{{ quiz.visited }}</td>
                        <td>{{ quiz.notVisited }}</td>
                        <td>{{ quiz.time }}</td>
                        <td>{{ quiz.date }}</td>
                        <td>{{ quiz.status }}</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- Quiz User Table -->
        <div id="card" style="justify-content: space-between;flex-direction: column;display:block">
            <div id="inrow">
                <div style="display: flex;align-items: center;gap: 5px;">
                    <label for="Quiz">
                        <h5>Quiz Analysis with User</h5>
                    </label>
                    <select v-model="quizUserFilter" @change="filterQuizUserTable" name="quiz" id="quiz" style="padding: 10px 15px;border-radius: 10px;">
                        <option value="all">All</option>
                        <option value="active">Active</option>
                        <option value="inactive">Inactive</option>
                        <option value="attempted">Attempted</option>
                        <option value="not-attempted">Not Attempted</option>
                        <option value="premium">Premium</option>
                        <option value="free">Free</option>
                    </select>
                </div>
                <div id="btns" style="display: flex;align-items: center;gap: 5px;">
                    <button class="btn btn-light" @click="exportQuizUserTable('csv')">Export as <i class="fa-solid fa-file-csv"></i></button>
                    <button class="btn btn-light" @click="exportQuizUserTable('pdf')">Export as <i class="fa-solid fa-file-pdf"></i></button>
                </div>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Quiz Id </th>
                        <th>Quiz Name</th>
                        <th>Highest Score</th>
                        <th>Average Score</th>
                        <th>Last Active Time</th>
                        <th>Topper </th>
                        <th>Till Attempted</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="quiz in filteredQuizUserTable" :key="quiz.id">
                        <td>{{ quiz.id }}</td>
                        <td>{{ quiz.name }}</td>
                        <td>{{ quiz.highestScore }}</td>
                        <td>{{ quiz.avgScore }}</td>
                        <td>{{ quiz.lastActive }}</td>
                        <td>{{ quiz.topper }}</td>
                        <td>{{ quiz.tillAttempted }}</td>
                        <td>{{ quiz.status }}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<script>
import apiClient from "../api";
import { Chart, registerables } from "chart.js";
Chart.register(...registerables);

export default {
    name: "QuizAnalytics",
    data() {
        return {
            inf: {
                total: 0,
                active: 0,
                upcoming: 0,
                question: 0,
                totalChange: 0,
                activeChange: 0,
                upcomingChange: 0,
                questionChange: 0

            },
            quizFilter: "all",
            quizUserFilter: "all",
            quizTable: [
               
            ],
            quizUserTable: [],
            attempt_list: [],
            attempted: 0,
            filteredQuizTable: [],
            filteredQuizUserTable: [],
            chart1: null,
            chart2: null
        };
    },
    methods: {
        fetchQuizData() {
            apiClient.get("/admin/quizAnalytics/fullData")
                .then(response => {
                    const data = response.data;
                    this.quizTable = data.quizTable;
                    this.quizUserTable = data.quizUserTable;
                    this.attempted = data.attempted;
                    this.attempt_list = data.attemptList;
                    this.inf = data.inf;
                    this.filterQuizTable();
            this.filterQuizUserTable();
            this.$nextTick(() => {
                this.renderGraphs();
            });
                })
                .catch(error => {
                    console.error("Error fetching quiz data:", error);
                });
        },
        filterQuizTable() {
            if (this.quizFilter === "all") {
                this.filteredQuizTable = this.quizTable;
            } 
            else if (this.quizFilter === "active") {
                this.filteredQuizTable = this.quizTable.filter(q => q.status.toLowerCase() === "active");
            } else if (this.quizFilter === "inactive") {
                this.filteredQuizTable = this.quizTable.filter(q => q.status.toLowerCase() === "inactive");
            } else if (this.quizFilter === "attempted") {
                this.filteredQuizTable = this.quizTable.filter(q => this.attempt_list.includes(q.id));
            } else if (this.quizFilter === "not-attempted") {
                this.filteredQuizTable = this.quizTable.filter(q => !this.attempt_list.includes(q.id));
            } else if (this.quizFilter === "premium") {
                this.filteredQuizTable = this.quizTable.filter(q => q.premium !== "Free");
            } else if (this.quizFilter === "free") {
                this.filteredQuizTable = this.quizTable.filter(q => q.premium === "Free");
            } else {
                this.filteredQuizTable = this.quizTable.filter(q => q.status.toLowerCase() === this.quizFilter);
            }
        },
        filterQuizUserTable() {
            if (this.quizUserFilter === "all") {
                this.filteredQuizUserTable = this.quizUserTable;
            }
            else if (this.quizUserFilter === "active") {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => q.status.toLowerCase() === "active");
            } else if (this.quizUserFilter === "inactive") {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => q.status.toLowerCase() === "inactive");
            } else if (this.quizUserFilter === "attempted") {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => this.attempt_list.includes(q.id));
            } else if (this.quizUserFilter === "not-attempted") {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => !this.attempt_list.includes(q.id));

            } else if (this.quizUserFilter === "premium") {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => q.premium !== "Free");
            } else if (this.quizUserFilter === "free") {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => q.premium === "Free");
            }

             else {
                this.filteredQuizUserTable = this.quizUserTable.filter(q => q.status.toLowerCase() === this.quizUserFilter);
            }
        },
        exportQuizTable(type) {
            if (type === "csv") {
                this.exportAsCSV(this.filteredQuizTable, [
                    "id", "name", "numQuestions",  "visited", "notVisited", "time", "date", "status"
                ], "quiz_table.csv");
            } else if (type === "pdf") {
                this.exportAsPDF(this.filteredQuizTable, [
                    "Quiz Id", "Quiz Name", "Num. of Ques.", "Visitor Count", "Not Visited", "Time", "Date of Generating", "Status"
                ], "quiz_table.pdf");
            }
        },
        exportQuizUserTable(type) {
            if (type === "csv") {
                this.exportAsCSV(this.filteredQuizUserTable, [
                    "id", "name", "highestScore", "avgScore", "lastActive", "topper", "tillAttempted", "status"
                ], "quiz_user_table.csv");
            } else if (type === "pdf") {
                this.exportAsPDF(this.filteredQuizUserTable, [
                    "Quiz Id", "Quiz Name", "Highest Score", "Average Score", "Last Active Time", "Topper", "Till Attempted", "Status"
                ], "quiz_user_table.pdf");
            }
        },
        exportAsCSV(data, fields, filename) {
            const replacer = (key, value) => value === null ? '' : value;
            const header = fields;
            const csv = [
                header.join(','),
                ...data.map(row => header.map(fieldName => JSON.stringify(row[fieldName], replacer)).join(','))
            ].join('\r\n');
            const blob = new Blob([csv], { type: 'text/csv' });
            const link = document.createElement('a');
            link.href = URL.createObjectURL(blob);
            link.download = filename;
            link.click();
            URL.revokeObjectURL(link.href);
        },
        exportAsPDF(data, headers, filename) {
            // Simple PDF export using window.print (for demo), for real use jsPDF or similar
            let html = '<table border="1" style="border-collapse:collapse;width:100%"><thead><tr>';
            headers.forEach(h => html += `<th>${h}</th>`);
            html += '</tr></thead><tbody>';
            data.forEach(row => {
                html += '<tr>';
                Object.values(row).forEach(val => html += `<td>${val}</td>`);
                html += '</tr>';
            });
            html += '</tbody></table>';
            const win = window.open('', '', 'width=900,height=700');
            win.document.write(`<html><head><title>${filename}</title></head><body>${html}</body></html>`);
            win.document.close();
        },
        renderGraphs() {
            const ctx1 = document.getElementById('quizCategory').getContext('2d');
            const ctx2 = document.getElementById('premiumFree').getContext('2d');
            // Destroy previous charts if they exist
            if (this.chart1) {
                this.chart1.destroy();
                this.chart1 = null;
            }
            if (this.chart2) {
                this.chart2.destroy();
                this.chart2 = null;
            }
            this.chart1 = new Chart(ctx1, {
                type: 'doughnut',
                data: {
                    labels: ['Active', 'Inactive', 'Attempted', 'Not Attempted'],
                    datasets: [{
                        label: 'Quiz Categories',
                        data: [
                            this.quizTable.filter(q => q.status === 'Active').length,
                            this.quizTable.filter(q => q.status === 'Inactive').length,
                            this.attempted,
                            this.quizTable.filter(q => !this.attempt_list.includes(q.id)).length
                        ],
                        backgroundColor: [
                            'rgba(255, 99, 132, 0.2)',
                            'rgba(54, 162, 235, 0.2)',
                            'rgba(255, 206, 86, 0.2)',
                            'rgba(75, 192, 192, 0.2)'
                        ],
                        borderColor: [
                            'rgba(255, 99, 132, 1)',
                            'rgba(54, 162, 235, 1)',
                            'rgba(255, 206, 86, 1)',
                            'rgba(75, 192, 192, 1)'
                        ],
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { position: 'top' },
                        title: { display: true, text: 'Quiz Analysis' },
                        tooltip: { enabled: true, mode: 'index', intersect: false }
                    }
                }
            });
            this.chart2 = new Chart(ctx2, {
                type: 'pie',
                data: {
                    labels: ['Premium', 'Free'],
                    datasets: [{
                        label: 'Premium vs Free Quizzes',
                        data: [
                            this.quizTable.filter(q => q.premium != 'Free').length,
                            this.quizTable.filter(q => q.premium === 'Free').length,
                        ], // Example: 2 premium, 2 free
                        backgroundColor: [
                            'rgba(75, 192, 192, 0.2)',
                            'rgba(153, 102, 255, 0.2)'
                        ],
                        borderColor: [
                            'rgba(75, 192, 192, 1)',
                            'rgba(153, 102, 255, 1)'
                        ],
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: { position: 'top' },
                        title: { display: true, text: 'Premium Quiz Chart' },
                        tooltip: {
                            callbacks: {
                                label: function (context) {
                                    let label = context.label || '';
                                    if (label) label += ': ';
                                    if (context.parsed !== null) label += context.parsed + '%';
                                    return label;
                                }
                            }
                        }
                    }
                }
            });
        }
          
        
    },
    mounted() {
        this.filterQuizTable();
        this.filterQuizUserTable();
        this.renderGraphs();
        this.fetchQuizData();
    }
};
</script>

<style scoped>
#inrow {
    display: flex;
    margin-bottom: 10px;
    align-items: center;
    justify-content: space-between;
}
table {
    width: 100%;
    display: table;
    border-collapse: collapse;
    border: 1px solid #ddd;
}
thead {
    background-color: #f4f4f4;
    position: sticky;
    top: 0;
    z-index: 1;
}
tbody {
    display: block;
    max-height: 250px;
    overflow-y: auto;
    overflow-x: hidden;
    width: 100%;
}
tbody::-webkit-scrollbar {
    display: none;
}
tr {
    display: table;
    table-layout: fixed;
    width: 100%;
}
th,
td {
    border: 1px solid #ddd;
    padding: 8px;
    text-align: center;
}
tbody tr:hover {
    background-color: #a9dfb7;
}
th {
    background-color: #f8f8f8;
}
canvas {
    margin: 20px 0;
    max-width: 600px;
    max-height: 350px;
}
#card {
    padding: 20px;
    background: #f1f2f6;
    border-radius: 15px;
    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
    display: flex;
    align-items: center;
    gap: 50px;
    margin-bottom: 20px;
}
.stat-card {
    position: relative;
    background-color: #f9f9f9;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 4px 4px 15px rgba(142, 68, 173, 0.3);
    width: 270px;
    padding-left: 40px;
    text-align: left;
    color: #333;
    border: 2px solid #ddd;
    transition: all 0.3s ease-in-out;
}
.stat-card:hover {
    background-color: #f1f2f6;
    transform: scale(1.05);
    box-shadow: 6px 6px 20px rgba(0, 0, 0, 0.3);
}
.stat-change {
    display: inline-flex;
    align-items: center;
    border: 1px solid grey;
    gap: 6px;
    margin-left: 10px;
    padding: 4px 8px;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.2);
    font-weight: bold;
    color: green;
}
.icon {
    position: absolute;
    top: -15px;
    left: -15px;
    background: white;
    padding: 10px;
    border-radius: 10%;
    box-shadow: 2px 2px 10px rgba(0, 0, 0, 0.2);
}
.icon i {
    font-size: 24px;
    color: green;
}
</style>