<template>
    <div id="details" class="details-container">
        <h3 class="section-title">
            Result: {{ subject.name || 'Subject Details' }}
        </h3>
        <div id="other" class="subject-info">
            <div id="img-sec" class="subject-image">
                <img :src="getSubjectImage(subject.image)" alt="Subject Image" class="subject-img">
            </div>
            <div id="data" class="subject-data">
                <ul>
                    <li><strong>Subject Name:</strong> {{ subject.name }}</li>
                    <li><strong>Subject id:</strong> {{ subject.id }}</li>
                    <li><strong>Subject Level:</strong> {{ subject.level }}</li>
                    <li><strong>Subject Descriptions:</strong> {{ subject.description }}</li>
                </ul>
            </div>
        </div>
        <div id="subject-visitor" class="graph-section">
            <div class="graph-card">
                <h4>Visitors (Monthly)</h4>
                <canvas ref="graphCanvas" class="graph-canvas"></canvas>
            </div>
            <div class="graph-card">
                <h4>Quizzes per Chapter</h4>
                <canvas ref="quizChapterCanvas" class="graph-canvas"></canvas>
            </div>
        </div>
        <div id="chapter-list">
            <h3 class="section-title" style="margin-bottom: 1rem;">Chapters in this Subject</h3>
            <table class="chapter-table">
                <thead>
                    <tr>
                        <th>Chapter No</th>
                        <th>Chapter Name</th>
                        <th>Chapter id</th>
                        <th>Subject id</th>
                        <th>Chapter Description</th>
                        <th>Total Quizes</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="(chapter, idx) in chapters" :key="chapter.id">
                        <td>{{ idx + 1 }}</td>
                        <td>{{ chapter.name }}</td>
                        <td>
                            <router-link :to="`/admin-panel/Dashboard/Chapter/${chapter.id}`" class="chapter-link">{{ chapter.id }}</router-link>
                        </td>
                        <td>{{ chapter.subjectId }}</td>
                        <td>{{ chapter.description }}</td>
                        <td>{{ chapter.totalQuizzes }}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>
<script>
import apiClient from '../api';
import { Chart, registerables } from 'chart.js';
Chart.register(...registerables);

export default {
  name: 'SearchSubject',
  data() {
    return {
      subject: {},
      chapters: [],
      defaultImg: 'https://via.placeholder.com/350x150?text=Subject+Image',
      chartVisitors: null,
      chartQuizzes: null,
      vistorCnt: 0, // Placeholder for visitor count
      userCnt: 0, // Placeholder for user count
    };
  },
  methods: {
        getSubjectImage(imageName) {
      return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
    },
    async fetchSubjectDetails() {
      const subjectId = this.$route.params.subjectId;
      try {
        const response = await apiClient.get(`/admin/subjects/${subjectId}`);
        this.subject = response.data.subject || {};
        this.chapters = response.data.chapters || [];
        this.vistorCnt = response.data.visitor_count || 0;
        this.userCnt = response.data.user_count || 0;
        this.renderGraphs(); // Call after data is ready
      } catch (error) {
        console.error('Error fetching subject details:', error);
      }
    },
    renderGraphs() {
      // Destroy existing charts if re-rendering
      if (this.chartVisitors) {
        this.chartVisitors.destroy();
      }
      if (this.chartQuizzes) {
        this.chartQuizzes.destroy();
      }

      // Visitors Chart
      const ctx1 = this.$refs.graphCanvas;
      if (ctx1) {
        this.chartVisitors = new Chart(ctx1, {
          type: 'bar',
          data: {
            labels: ['Total Visitors', 'Total Users'],
            datasets: [{
              label: 'Visitors',
              data: [this.vistorCnt, this.userCnt], // Replace with dynamic data if needed
              borderColor: '#1976d2',
              backgroundColor: 'rgba(25, 118, 210, 0.2)',
            }],
          },
          options: {
            responsive: true,
            plugins: {
              legend: { display: false },
            },
          },
        });
      }

      // Quizzes per Chapter Chart
      const ctx2 = this.$refs.quizChapterCanvas;
      if (ctx2) {
        this.chartQuizzes = new Chart(ctx2, {
          type: 'bar',
          data: {
            labels: this.chapters.map(ch => ch.name),
            datasets: [{
              label: 'Quizzes per Chapter',
              data: this.chapters.map(ch => ch.totalQuizzes),
              backgroundColor: '#42a5f5',
            }],
          },
          options: {
            responsive: true,
            plugins: {
              legend: { display: false },
            },
          },
        });
      }
    },
  },
    watch: {
            '$route.params.subjectId': 'fetchSubjectDetails',
        },
  mounted() {
    this.fetchSubjectDetails();
   // Refresh every 1 second
  },
};
</script>

<style scoped>
.details-container {
    background: #fff;
    border-radius: 18px;
    box-shadow: 0 6px 32px #0002;
    padding: 2.5rem;

}

.section-title {
    color: #1976d2;
    border-bottom: 2px solid #1976d2;
    padding-bottom: 0.5rem;
    margin-bottom: 1.5rem;
    font-weight: 700;
    letter-spacing: 1px;
}

.subject-info {
    display: flex;
    gap: 2.5rem;
    align-items: flex-start;
    margin-bottom: 2.5rem;
}

.subject-image {
    flex: 0 0 120px;
}

.subject-img {
    width: 350px;
    height: 150px;
    border-radius: 14px;
    background: #e3e3e3;
    object-fit: cover;
    border: 2.5px solid #1976d2;
    box-shadow: 0 2px 12px #1976d220;
}

.subject-data ul {
    list-style: none;
    padding: 0;
    margin: 0;
}

.subject-data li {
    margin-bottom: 0.7rem;
    font-size: 1.08rem;
}

.subject-data strong {
    color: #1976d2;
    font-weight: 600;
}

.graph-section {
    display: flex;
    gap: 2.5rem;
    margin-bottom: 2.5rem;
    justify-content: stretch;
}

.graph-card {
    background: linear-gradient(135deg, #e3f0fc 0%, #f5f7fa 100%);
    border-radius: 14px;
    box-shadow: 0 2px 12px #1976d220;
    padding: 1.5rem 1rem 1rem 1rem;
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    min-width: 320px;
}

.graph-card h4 {
    color: #1976d2;
    margin-bottom: 1rem;
    font-size: 1.1rem;
    font-weight: 600;
    letter-spacing: 0.5px;
}

.graph-canvas {
    width: 100% !important;
    height: 220px !important;
    max-width: 400px;
    background: #f5f7fa;
    border-radius: 10px;
    box-shadow: 0 1px 6px #1976d220;
    margin: 0 auto;
    display: block;
}

.chapter-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: #fafbfc;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 2px 8px #0001;
    font-size: 1.03rem;
}

.chapter-table th, .chapter-table td {
    padding: 0.85rem 0.7rem;
    text-align: left;
}

.chapter-table thead tr {
    background: linear-gradient(90deg, #1976d2 80%, #42a5f5 100%);
    color: #fff;
}

.chapter-table tbody tr {
    border-bottom: 1px solid #e3e3e3;
    transition: background 0.2s;
}

.chapter-table tbody tr:hover {
    background: #e3f0fc;
}

.chapter-link {
    color: #1976d2;
    text-decoration: underline;
    font-weight: 500;
    transition: color 0.2s;
}

.chapter-link:hover {
    color: #0d47a1;
}
</style>