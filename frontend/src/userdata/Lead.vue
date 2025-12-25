<template>
  <div class="dashboard-container">
    <!-- Global Rank Analysis Card -->
    <div class="card chart-card">
      <div class="card-header">
        <h3><i class="fas fa-chart-line"></i> Global Rank Analysis</h3>
        <div class="select-group">
          <label>Chart Type:</label>
          <select @change="updateChart">
            <option value="line">Line</option>
            <option value="bar">Bar</option>
            <option value="pie">Pie</option>
            <option value="doughnut">Doughnut</option>
            <option value="radar">Radar</option>
            <option value="polarArea">Polar Area</option>
          </select>
        </div>
      </div>
      <div class="chart-wrapper">
        <canvas id="performanceChart"></canvas>
      </div>
    </div>

    <!-- Global Rank Data Table -->
    <div class="card table-card">
      <div class="card-header">
        <h3><i class="fas fa-globe"></i> Global Rank Data</h3>
      </div>
      <div class="table-responsive">
        <table>
          <thead>
            <tr>
              <th>Sr.No</th>
              <th>Profile</th>
              <th>User</th>
              <th>Full Name</th>
              <th>Global Rank</th>
              <th>Quiz Attempted</th>
              <th>Level</th>
              <th>Badges</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(user, idx) in globalRankData" :key="user.username">
              <td>{{ idx + 1 }}</td>
              <td>
                
                <span class="user-avatar">
                  <span v-if="!user.avatar">{{ getInitials(user.fullName) }}</span>
                  <img v-else :src="user.avatar" :alt="user.fullName" />
                </span>
                
              </td>
              <td><span class="username spaced">{{ user.username }}</span></td>
              <td>{{ user.fullName }}</td>
              <td><span class="rank-badge">{{ user.globalRank }}</span></td>
              <td>{{ user.quizAttempted }}</td>
              <td>
                <span class="level-pill" :class="'level-' + user.level">
                  <i class="fas fa-star"></i> {{ user.level }}
                </span>
              </td>
              <td>
                <span v-for="n in user.badges" :key="n" class="badge-icon">
                  <i class="fas fa-medal"></i>
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Quiz Rank Analysis Table -->
    <div class="card table-card">
      <div class="card-header">
      <h3><i class="fas fa-trophy"></i> Quiz Rank Analysis</h3>
      <div class="select-group">
        <label>Choose a Quiz:</label>
        <select v-model="selectedQuizId" @change="updateQuiz">
        <option v-for="quiz in quizzes" :key="quiz.id" :value="quiz.id">{{ quiz.name }}</option>
        </select>
      </div>
      </div>
      <div class="table-responsive">
      <table>
        <thead>
        <tr>
          <th>Sr.No</th>
          <th>Profile</th>
          <th>User</th>
          <th>Full Name</th>
          <th>Quiz Rank</th>
          <th>Quiz Attempted</th>
          <th>Level</th>
          <th>Badges</th>
        </tr>
        </thead>
        <tbody>
        <tr v-for="(user, idx) in quizRankData" :key="user.username">
          <td>{{ idx + 1 }}</td>
          <td>
          <span class="user-avatar">
            <span v-if="!user.avatar">{{ getInitials(user.fullName) }}</span>
            <img v-else :src="user.avatar" :alt="user.fullName" />
          </span>
          </td>
          <td><span class="username spaced">{{ user.username }}</span></td>
          <td>{{ user.fullName }}</td>
          <td><span class="rank-badge">{{ user.quizRank }}</span></td>
          <td>{{ user.quizAttempted }}</td>
          <td>
          <span class="level-pill" :class="'level-' + getLevelNumber(user.level)">
            <i class="fas fa-star"></i> {{ user.level }}
          </span>
          </td>
          <td>
          <span v-for="n in user.badges" :key="n" class="badge-icon">
            <i class="fas fa-medal"></i>
          </span>
          </td>
        </tr>
        </tbody>
      </table>
      </div>
    </div>
    </div>
  </template>

  <script>
  import { Chart, registerables } from "chart.js";
  import apiClient from "../api";
  Chart.register(...registerables);

  export default {
    name: "UserDashboard",
    data() {
    return {
      chart: null,
      selectedQuizId: "",
      quizzes: [],
      globalRankData: [],
      quizRankDataAll: {},
      quizRankData: []
    };
    },
    async mounted() {
    await this.fetchQuizzes();
    await this.fetchGlobalRankData();
    await this.fetchQuizRankDataAll();
    this.createPerformanceChart("line");
    // Set selectedQuizId to first quiz if not set
    if (!this.selectedQuizId && this.quizzes.length) {
      this.selectedQuizId = this.quizzes[0].id;
    }
    this.updateQuiz();
    },
    watch: {
    selectedQuizId() {
      this.updateQuiz();
    }
    },
    methods: {
    getInitials(name) {
      if (!name) return "U";
      return name
      .split(" ")
      .map((n) => n[0])
      .join("")
      .toUpperCase();
    },
    getLevelNumber(level) {
      // Handles both "Level 1" and numeric level
      if (typeof level === "string" && level.toLowerCase().startsWith("level")) {
      return level.replace(/[^0-9]/g, "");
      }
      return level;
    },
    createPerformanceChart(type) {
      const ctx = document.getElementById("performanceChart").getContext("2d");
      if (this.chart) this.chart.destroy();
      // Example: Use the first user's globalRank for each month (replace with real data)
      const rankData = this.globalRankData.length
      ? Array(12).fill(this.globalRankData[0].globalRank)
      : [5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8];
      this.chart = new Chart(ctx, {
      type: type,
      data: {
        labels: [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
        ],
        datasets: [
        {
          label: "Global Rank",
          data: rankData,
          backgroundColor: [
          "#6a82fb", "#fc5c7d", "#43cea2", "#185a9d", "#f7971e", "#f953c6",
          "#43cea2", "#ff6a00", "#36d1c4", "#ff512f", "#1d976c", "#f857a6"
          ],
          borderColor: "#22223b",
          borderWidth: 2,
          tension: 0.4
        }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
        legend: {
          display: true,
          position: "top"
        }
        },
        scales: (type === "line" || type === "bar")
        ? {
          x: { title: { display: true, text: "Months" } },
          y: {
            title: { display: true, text: "Rank" },
            beginAtZero: false,
            reverse: true // Invert so rank 1 is at the top
          }
          }
        : {}
      }
      });
    },
    updateChart(event) {
      this.createPerformanceChart(event.target.value);
    },
    updateQuiz() {
      this.quizRankData = this.quizRankDataAll[this.selectedQuizId] || [];
    },
    async fetchQuizzes() {
      try {
      const res = await apiClient.get("/user/quizzes");
      this.quizzes = res.data;
      if (this.quizzes.length && !this.selectedQuizId) {
        this.selectedQuizId = this.quizzes[0].id;
      }
      } catch (e) {
      // fallback to static quizzes if needed
      this.quizzes = [
        { id: "mad1", name: "Modern Application Development 1" },
        { id: "mad2", name: "Modern Application Development 2" }
      ];
      if (!this.selectedQuizId) {
        this.selectedQuizId = this.quizzes[0].id;
      }
      }
    },
    async fetchGlobalRankData() {
      try {
      const res = await apiClient.get("/user/global-rank");
      this.globalRankData = res.data;
      } catch (e) {
      // fallback to static data if needed
      this.globalRankData = [
        {
        username: "singh@129",
        fullName: "Yash",
        avatar: "",
        globalRank: 5,
        quizAttempted: 10,
        level: 5,
        badges: 2
        }
      ];
      }
    },
    async fetchQuizRankDataAll() {
      try {
      const res = await apiClient.get("/user/quiz-rank");
      // Expected: { quizId1: [...], quizId2: [...] }
      this.quizRankDataAll = res.data;
      } catch (e) {
      // fallback to static data if needed
      this.quizRankDataAll = {
        mad1: [
        {
          username: "singh@129",
          fullName: "Yash",
          avatar: "",
          quizRank: 5,
          quizAttempted: 10,
          level: 5,
          badges: 2
        }
        ]
      };
      }
    }
    }
  };
  </script>

<style scoped>
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');

.dashboard-container {
  display: flex;
  flex-direction: column;
  gap: 2rem;
  padding: 2vw;
  background: linear-gradient(135deg, #f8fafc 0%, #e0eafc 100%);
  min-height: 100vh;
}

.card {
  background: linear-gradient(120deg, #7bcbe6 0%, #e6e0de 100%);
  border-radius: 18px;
  box-shadow: 0 6px 32px 0 rgba(80, 80, 120, 0.12);
  padding: 2rem;
  transition: box-shadow 0.2s;
  margin-bottom: 0;
}

.card:hover {
  box-shadow: 0 10px 40px 0 rgba(80, 80, 120, 0.18);
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1.5rem;
  margin-bottom: 1.2rem;
}

.card-header h3 {
  margin: 0;
  font-weight: 700;
  color: #22223b;
  letter-spacing: 1px;
  display: flex;
  align-items: center;
  gap: 0.7rem;
}

.select-group {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.select-group label {
  font-weight: 500;
  color: #22223b;
}
img{
  width: 36px;
  height: 36px;
  border-radius: 50%;
  object-fit: cover;
}
.select-group select {
  padding: 0.5rem 1.2rem;
  border-radius: 8px;
  border: 1px solid #b2bec3;
  background: #fff;
  font-size: 1rem;
  font-weight: 500;
  outline: none;
  transition: border 0.2s;
}

.select-group select:focus {
  border: 1.5px solid #6a82fb;
}

.table-card {
  background: linear-gradient(120deg, #fdfbfb 0%, #ebedee 100%);
}

.table-responsive {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  background: transparent;
  font-size: 1rem;
}

thead tr {
  background: #6a82fb;
  color: #fff;
}

th, td {
  padding: 0.85rem 0.7rem;
  text-align: center;
  border-bottom: 1.5px solid #e0e0e0;
}

tbody tr {
  background: #fff;
  transition: background 0.2s;
}

tbody tr:hover {
  background: #f1f8e9;
}

.user-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, #6a82fb 0%, #fc5c7d 100%);
  color: #fff;
  font-weight: bold;
  font-size: 1.1rem;
  margin-right: 0.8rem;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(106,130,251,0.15);
  vertical-align: middle;
}

.username.spaced {
  margin-left: 0.6rem;
  vertical-align: middle;
}

.rank-badge {
  display: inline-block;
  padding: 0.3em 0.8em;
  border-radius: 12px;
  font-weight: 700;
  font-size: 0.98rem;
  background: linear-gradient(90deg, #43cea2 0%, #185a9d 100%);
  color: #fff;
  box-shadow: 0 1px 4px rgba(67,206,162,0.08);
}

.level-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.3em;
  padding: 0.3em 0.9em;
  border-radius: 999px;
  font-size: 0.95rem;
  font-weight: 600;
  background: #e0eafc;
  color: #22223b;
  box-shadow: 0 1px 4px rgba(106,130,251,0.08);
  transition: background 0.2s;
}

.level-5 { background: #b2fefa; color: #22223b; }
.level-10 { background: #f6d365; color: #22223b; }
.level-15 { background: #fda085; color: #22223b; }

.badge-icon {
  color: #ffd700;
  font-size: 1.2em;
  margin: 0 0.1em;
  vertical-align: middle;
}

.chart-wrapper {
  width: 100%;
  
  height: 320px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-wrapper canvas {
  width: 100% !important;
  height: 100% !important;

  max-height: 320px;
}

@media (max-width: 900px) {
  .dashboard-container {
    padding: 1vw;
    gap: 1.2rem;
  }
  .card {
    padding: 1rem;
  }
  th, td {
    padding: 0.5rem 0.3rem;
    font-size: 0.95rem;
  }
  .chart-wrapper {
    max-width: 100%;
    height: 220px;
  }
}

@media (max-width: 600px) {
  .dashboard-container {
    gap: 0.7rem;
    padding: 0.5vw;
  }
  .card-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  .table-responsive {
    overflow-x: auto;
  }
  table, thead, tbody, th, td, tr {
    font-size: 0.93rem;
  }
  .chart-wrapper {
    max-width: 100%;
    height: 160px;
  }
}
</style>
