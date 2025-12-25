<template>
    <div>
        <!-- Stats Cards -->
        <div id="card" style="justify-content: space-between;flex-wrap: wrap;padding: 30px;">
            <div class="stat-card">
                <h6><strong>Total Users</strong></h6>
                <h5>
                    {{ stats.totalUsers }}
                    <span class="stat-change" style="color: skyblue;border-color: skyblue;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ stats.totalUsersChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i style="color: skyblue" class="fa-solid fa-user"></i>
                </div>
            </div>
            <div class="stat-card">
                <h6><strong>Total Active Users</strong></h6>
                <h5>
                    {{ stats.activeUsers }}
                    <span class="stat-change" style="border-color: green;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ stats.activeUsersChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i class="fa-solid fa-user"></i>
                </div>
            </div>
            <div class="stat-card">
                <h6><strong>Total User Involved in Quiz</strong></h6>
                <h5>
                    {{ stats.quizUsers }}
                    <span class="stat-change" style="color: orange;border-color: orange;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ stats.quizUsersChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i style="color: orange" class="fa-solid fa-user"></i>
                </div>
            </div>
            <div class="stat-card">
                <h6><strong>Total Del. and Deact. request</strong></h6>
                <h5>
                    {{ stats.delDeactRequests }}
                    <span class="stat-change" style="color: red;border-color: red;">
                        <i class="fa-solid fa-arrow-trend-up"></i> {{ stats.delDeactRequestsChange }}%
                    </span>
                </h5>
                <div class="icon">
                    <i style="color: red;" class="fa-solid fa-user"></i>
                </div>
            </div>
        </div>

        <!-- User Analysis Graphs -->
        <div id="card" style="display: block;">
            <h5>Analysis</h5>
            <div id="grap" style="display: flex;align-items: center;gap: 10px;">
                <canvas id="quizCategory" style="border-right: 1px solid grey"></canvas>
                <canvas id="premiumFree"></canvas>
            </div>
        </div>

        <!-- Deletion and Deactivation Table (No Graphs) -->
        <div id="card" style="display: block;">
            <h5>Deletion and Deactivation</h5>
            <table>
                <thead>
                    <tr>
                        <th>Sr.No</th>
                        <th>Username</th>
                        <th>Email</th>
                        <th>Account Creation Date</th>
                        <th>Request Date</th>
                        <th>Days Left to Action</th>
                        <th>Request Type</th>
                     
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="(req, idx) in requests" :key="req.id">
                        <td>{{ idx + 1 }}</td>
                        <td>{{ req.username }}</td>
                        <td>{{ req.email }}</td>
                        <td>{{ req.accountCreation }}</td>
                        <td>{{ req.requestDate }}</td>
                        <td>{{ req.daysLeft }}</td>
                        <td>{{ req.type }}</td>
                
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- User Analysis Table -->
        <div id="card" style="justify-content: space-between;flex-direction: column;display:block">
            <div id="inrow">
                <div style="display: flex;align-items: center;gap: 5px;">
                    <label for="userFilter">
                        <h5>User Analysis</h5>
                    </label>
                    <select id="userFilter" v-model="userFilter" style="padding: 10px 15px;border-radius: 10px;">
                        <option value="all">All</option>
                        <option value="active">Active</option>
                        <option value="inactive">Inactive</option>
           
                    </select>
                </div>
                <div id="btns" style="display: flex;align-items: center;gap: 5px;">
                    <button class="btn btn-light" @click="exportUsersCSV">
                        Export as <i class="fa-solid fa-file-csv"></i>
                    </button>
                </div>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Sr.no</th>
                        <th>Username</th>
                        <th>Email</th>
                        <th>Account Creation Date</th>
                        <th>Total Quiz Attempted</th>
                        <th>Badges</th>
                        <th>Last Active</th>
                        <th>Level</th>
                    
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="(user, idx) in filteredUsers" :key="user.id">
                        <td>{{ idx + 1 }}</td>
                        <td>{{ user.username }}</td>
                        <td>{{ user.email }}</td>
                        <td>{{ user.accountCreation }}</td>
                        <td>{{ user.quizAttempted }}</td>
                        <td>{{ user.badges }}</td>
                        <td>{{ user.lastActive }}</td>
                        <td>{{ user.level }}</td>
                     
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- Requests Table -->
        <div id="card" style="justify-content: space-between;flex-direction: column;display:block">
            <div id="inrow">
                <div style="display: flex;align-items: center;gap: 5px;">
                    <label for="requestFilter">
                        <h5>User Analysis on Request Basis</h5>
                    </label>
                    <select id="requestFilter" v-model="requestFilter" style="padding: 10px 15px;border-radius: 10px;">
                        <option value="all">All</option>
                        <option value="deletion">Deletion</option>
                        <option value="deactivation">Deactivation</option>
               
                    </select>
                </div>
                <div id="btns" style="display: flex;align-items: center;gap: 5px;">
                    <button class="btn btn-light" @click="exportRequestsCSV">
                        Export as <i class="fa-solid fa-file-csv"></i>
                    </button>
                </div>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Sr.No</th>
                        <th>Username</th>
                        <th>Email</th>
                        <th>Account Creation Date</th>
                        <th>Request Date</th>
                        <th>Days Left to Action</th>
                        <th>Request Type</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="(req, idx) in filteredRequests" :key="req.id">
                        <td>{{ idx + 1 }}</td>
                        <td>{{ req.username }}</td>
                        <td>{{ req.email }}</td>
                        <td>{{ req.accountCreation }}</td>
                        <td>{{ req.requestDate }}</td>
                        <td>{{ req.daysLeft }}</td>
                        <td>{{ req.type }}</td>
                        <td>{{ req.status }}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<script>
import { Chart, registerables } from "chart.js";
Chart.register(...registerables);
import apiClient from "../api";
export default {
    name: "UserAnalytics",
    data() {
        return {
            stats: {
                totalUsers: 0,
                totalUsersChange: 0,
                activeUsers: 0,
                activeUsersChange: 0,
                quizUsers: 0,
                quizUsersChange: 0,
                delDeactRequests: 0,
                delDeactRequestsChange: 0
            },
            users: [],
            requests: [],
            userFilter: "all",
            requestFilter: "all",
            _quizCategoryChart: null,
            _premiumFreeChart: null
        };
    },
    computed: {
        filteredUsers() {
            if (this.userFilter === "all") return this.users;
            if (this.userFilter === "active") return this.users.filter(u => u.status === "active");
            if (this.userFilter === "inactive") return this.users.filter(u => u.status === "inactive");

            return this.users;
        },
        filteredRequests() {
            if (this.requestFilter === "all") return this.requests;
            if (this.requestFilter === "deletion") return this.requests.filter(r => r.type === "Deletion");
            if (this.requestFilter === "deactivation") return this.requests.filter(r => r.type === "Deactivation");
          
        
            return this.requests;
        }
    },
    methods: {

        async fetchData() {
            try {
                const response = await apiClient.get("/admin/userAnalytics/data");
                this.stats = { ...response.data.stats };
                this.users = response.data.users;
                this.requests = response.data.requests;
            } catch (error) {
                console.error("Error fetching user analytics data:", error);
            }
        },

        exportUsersCSV() {
            const headers = ["Sr.no", "Username", "Email", "Account Creation Date", "Total Quiz Attempted", "Badges", "Last Active", "Level"];
            const rows = this.filteredUsers.map((u, idx) => [
                idx + 1, u.username, u.email, u.accountCreation, u.quizAttempted, u.badges, u.lastActive, u.level
            ]);
            this.downloadCSV([headers, ...rows], "users.csv");
        },
        exportRequestsCSV() {
            const headers = ["Sr.No", "Username", "Email", "Account Creation Date", "Request Date", "Days Left to Action", "Request Type", "Status"];
            const rows = this.filteredRequests.map((r, idx) => [
                idx + 1, r.username, r.email, r.accountCreation, r.requestDate, r.daysLeft, r.type, r.status
            ]);
            this.downloadCSV([headers, ...rows], "requests.csv");
        },
        downloadCSV(rows, filename) {
            const csv = rows.map(row => row.map(String).map(s => `"${s.replace(/"/g, '""')}"`).join(",")).join("\n");
            const blob = new Blob([csv], { type: "text/csv" });
            const link = document.createElement("a");
            link.href = URL.createObjectURL(blob);
            link.download = filename;
            link.click();
            URL.revokeObjectURL(link.href);
        },
        renderGraphs() {
            this.$nextTick(() => {
                if (!this.stats) return;
                const quizCategoryCanvas = document.getElementById('quizCategory');
                const premiumFreeCanvas = document.getElementById('premiumFree');
                if (!quizCategoryCanvas || !premiumFreeCanvas) return;

                // Destroy previous charts if they exist
                if (this._quizCategoryChart) {
                    this._quizCategoryChart.destroy();
                }
                if (this._premiumFreeChart) {
                    this._premiumFreeChart.destroy();
                }

                this._quizCategoryChart = new Chart(quizCategoryCanvas.getContext('2d'), {
                    type: 'polarArea',
                    data: {
                        labels: ['Active', 'Inactive', 'Involved in Quiz', 'Del. and Deact.'],
                        datasets: [{
                            label: 'User Categories',
                            data: [
                                this.stats.activeUsers || 0,
                                (this.stats.totalUsers || 0) - (this.stats.activeUsers || 0),
                                this.stats.quizUsers || 0,
                                this.stats.delDeactRequests || 0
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
                            title: { display: true, text: 'User Analysis' },
                            tooltip: { enabled: true, mode: 'index', intersect: false }
                        }
                    }
                });

                this._premiumFreeChart = new Chart(premiumFreeCanvas.getContext('2d'), {
                    type: 'pie',
                    data: {
                        labels: ['Active', 'Involved in Quiz'],
                        datasets: [{
                            label: 'Active vs Involved in Quiz',
                            data: [
                                this.stats.activeUsers || 0,
                                this.stats.quizUsers || 0
                            ],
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
                            title: { display: true, text: 'User Activity' },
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
            });
        }
    },
    mounted() {
        this.fetchData().then(() => {
            this.renderGraphs();
        });
    }
};
</script>

<style scoped>
i{
        font-size: 18px;
}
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
        word-wrap: break-word;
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
