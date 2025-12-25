<template>
  <div id="Analysis">
    <div class="header-row">
      <h1 class="main-title">📊 Quiz Analysis</h1>
      <button class="print-btn" @click="printPage">🖨️ Print</button>
    </div>
    <p class="subtitle">A visual summary of your quiz performance and history.</p>
    <div id="graphs" class="graphs-grid">
      <div class="graph-card">
        <h3>Quiz Attempted vs Total Quiz</h3>
        <canvas id="quizAttemptedChart"></canvas>
      </div>
      <div class="graph-card">
        <h3>Total Correct vs Total Questions</h3>
        <canvas id="correctChart"></canvas>
      </div>
      <div class="graph-card">
        <h3>Incorrect vs Skipped vs Total</h3>
        <canvas id="incorrectSkippedChart"></canvas>
      </div>
      <div class="graph-card">
        <h3>Summary</h3>
        <canvas id="summaryChart"></canvas>
      </div>
    </div>
    <div id="AttemptHistory" class="history-section">
      <h2>Attempt History</h2>
      <table class="history-table">
        <thead>
          <tr>
            <th>#</th>
            <th>Quiz Name</th>
            <th>Subject Name</th>
            <th>Chapter Name</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(attempt, idx) in attemptHistory" :key="attempt.id">
            <td>{{ idx + 1 }}</td>
            <td>{{ attempt.quizName }}</td>
            <td>{{ attempt.subjectName }}</td>
            <td>{{ attempt.chapterName }}</td>
            <td>
              <button class="view-btn" @click="viewAttempt(attempt.quiz_id, attempt.user_id)">View</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import Chart from 'chart.js/auto'
import apiClient from '../api'

export default {
  name: 'Analysis',
  data() {
    return {
      totalQuiz: 0,
      attemptedQuiz: 0,
      totalQuestions: 0,
      totalCorrect: 0,
      totalIncorrect: 0,
      totalSkipped: 0,
      attemptHistory: []
    }
  },

  methods: {
    viewAttempt(quizId, userId) {
      this.$router.push({ name: 'Success', params: { "username": this.username, "quizId": quizId } })
    },
    async fetchData() {
      try {
        const response = await apiClient.get('/user/attempts')
        this.attemptHistory = response.data.attemptHistory
        this.totalQuiz = response.data.totalQuiz
        this.attemptedQuiz = response.data.attemptedQuiz
        this.totalQuestions = response.data.totalQuestions
        this.totalCorrect = response.data.totalCorrect
        this.totalIncorrect = response.data.totalIncorrect
        this.totalSkipped = response.data.totalSkipped
  

      } catch (error) {
        console.error('Error fetching attempt history:', error)
      }
    },
    printPage() {
      window.print()
    }
  },
  mounted() {
    this.fetchData().then(() => {
      this.renderCharts();
    });
  },
  methods: {
    viewAttempt(quizId, userId) {
      this.$router.push({ name: 'Success', params: { "username": this.username, "quizId": quizId } })
    },
    async fetchData() {
      try {
        const response = await apiClient.get('/user/attempts')
        this.attemptHistory = response.data.attemptHistory
        this.totalQuiz = response.data.totalQuiz
        this.attemptedQuiz = response.data.attemptedQuiz
        this.totalQuestions = response.data.totalQuestions
        this.totalCorrect = response.data.totalCorrect
        this.totalIncorrect = response.data.totalIncorrect
        this.totalSkipped = response.data.totalSkipped
      } catch (error) {
        console.error('Error fetching attempt history:', error)
      }
    },
    printPage() {
      window.print()
    },
    renderCharts() {
      // Destroy existing charts if needed (optional, for repeated renders)
      if (this.quizAttemptedChart) this.quizAttemptedChart.destroy();
      if (this.correctChart) this.correctChart.destroy();
      if (this.incorrectSkippedChart) this.incorrectSkippedChart.destroy();
      if (this.summaryChart) this.summaryChart.destroy();

      // Defensive: avoid negative or NaN values
      const attempted = Math.max(0, this.attemptedQuiz);
      const total = Math.max(0, this.totalQuiz);
      const notAttempted = Math.max(0, total - attempted);

      const correct = Math.max(0, this.totalCorrect);
      const totalQuestions = Math.max(0, this.totalQuestions);
      const other = Math.max(0, totalQuestions - correct);

      const incorrect = Math.max(0, this.totalIncorrect);
      const skipped = Math.max(0, this.totalSkipped);

      // Quiz Attempted vs Total Quiz
      this.quizAttemptedChart = new Chart(document.getElementById('quizAttemptedChart'), {
        type: 'doughnut',
        data: {
          labels: ['Attempted', 'Not Attempted'],
          datasets: [{
            data: [attempted, notAttempted],
            backgroundColor: ['#4caf50', '#e0e0e0'],
            borderWidth: 2,
          }]
        },
        options: {
          plugins: {
            legend: { position: 'bottom' }
          }
        }
      });

      // Total Correct vs Total Questions
      this.correctChart = new Chart(document.getElementById('correctChart'), {
        type: 'pie',
        data: {
          labels: ['Correct', 'Other'],
          datasets: [{
            data: [correct, other],
            backgroundColor: ['#2196f3', '#ffc107'],
            borderWidth: 2,
          }]
        },
        options: {
          plugins: {
            legend: { position: 'bottom' }
          }
        }
      });

      // Incorrect vs Skipped vs Total
      this.incorrectSkippedChart = new Chart(document.getElementById('incorrectSkippedChart'), {
        type: 'bar',
        data: {
          labels: ['Incorrect', 'Skipped', 'Total'],
          datasets: [{
            label: 'Count',
            data: [incorrect, skipped, totalQuestions],
            backgroundColor: ['#f44336', '#9e9e9e', '#607d8b'],
            borderRadius: 8,
            borderWidth: 2,
          }]
        },
        options: {
          indexAxis: 'y',
          plugins: { legend: { display: false } },
          scales: {
            x: { grid: { color: '#ececec' } },
            y: { grid: { color: '#ececec' } }
          }
        }
      });

      // Summary
      this.summaryChart = new Chart(document.getElementById('summaryChart'), {
        type: 'doughnut',
        data: {
          labels: ['Correct', 'Incorrect', 'Skipped'],
          datasets: [{
            data: [correct, incorrect, skipped],
            backgroundColor: ['#4caf50', '#f44336', '#9e9e9e'],
            borderWidth: 2,
          }]
        },
        options: {
          plugins: {
            legend: { position: 'bottom' }
          }
        }
      });
    }
  }
}
</script>

<style scoped>
#Analysis {
 

  background: #fff;
  border-radius: 18px;
  box-shadow: 0 4px 24px #0001;
  padding: 2rem 2.5rem;
}
.header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.2em;
}
.main-title {
  text-align: left;
  font-size: 2.2rem;
  font-weight: 700;
  color: #1976d2;
  letter-spacing: 1px;
  margin: 0;
}
.print-btn {
  background: linear-gradient(90deg, #43cea2 0%, #185a9d 100%);
  color: #fff;
  border: none;
  border-radius: 6px;
  padding: 8px 22px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  box-shadow: 0 2px 8px #0001;
  transition: background 0.2s;
}
.print-btn:hover {
  background: linear-gradient(90deg, #185a9d 0%, #43cea2 100%);
}
.subtitle {
  text-align: center;
  color: #666;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}
.graphs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 2rem;
  margin-bottom: 2.5rem;
}
.graph-card {
  background: #f8fafc;
  border-radius: 14px;
  box-shadow: 0 2px 8px #0001;
  padding: 1.2rem 1rem 1.5rem 1rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  transition: box-shadow 0.2s;
}
.graph-card:hover {
  box-shadow: 0 6px 24px #0002;
}
.graph-card h3 {
  margin-bottom: 1rem;
  color: #333;
  font-size: 1.08rem;
  font-weight: 600;
  letter-spacing: 0.5px;
}
.history-section {
  margin-top: 2.5rem;
}
.history-section h2 {
  color: #1976d2;
  font-size: 1.3rem;
  margin-bottom: 1rem;
  font-weight: 600;
}
.history-table {
  width: 100%;
  border-collapse: collapse;
  background: #f8fafc;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 8px #0001;
}
.history-table th, .history-table td {
  padding: 0.7em 1em;
  text-align: center;
}
.history-table th {
  background: #e3f2fd;
  color: #1976d2;
  font-weight: 600;
  font-size: 1rem;
}
.history-table tr:nth-child(even) {
  background: #f1f8e9;
}
.history-table tr:hover {
  background: #e3f2fd;
  transition: background 0.2s;
}
.view-btn {
  background: linear-gradient(90deg, #1976d2 60%, #64b5f6 100%);
  color: #fff;
  border: none;
  border-radius: 6px;
  padding: 6px 18px;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.2s;
}
.view-btn:hover {
  background: linear-gradient(90deg, #1565c0 60%, #42a5f5 100%);
}
@media (max-width: 900px) {
  #Analysis {
    padding: 1rem;
  }
  .graphs-grid {
    grid-template-columns: 1fr;
  }
  .header-row {
    flex-direction: column;
    gap: 1rem;
    align-items: stretch;
  }
  .main-title {
    text-align: center;
  }
}
</style>