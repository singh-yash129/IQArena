<template>
    <div id="details" class="details-container">
        <h3 class="section-title">
               Result: {{ chapter.name || 'Chapter Details' }}
        </h3>
        <div id="other" class="subject-info">
            <div id="img-sec" class="subject-image">
                <img :src="getChapterImage(chapter.image)" alt="Chapter Image" class="subject-img">
            </div>
            <div id="data" class="subject-data">
                <ul>
                    <li><strong>Chapter Name:</strong> {{ chapter.name }}</li>
                    <li><strong>Chapter id:</strong> {{ chapter.id }}</li>
                    <li><strong>Subject id:</strong> {{ chapter.subjectId }}</li>
                    <li><strong>Chapter Description:</strong> {{ chapter.description }}</li>
                </ul>
            </div>
        </div>
        <div id="subject-visitor" class="graph-section">
            <div class="graph-card">
                <h4>Visitors (Monthly)</h4>
                <canvas ref="graphCanvas" class="graph-canvas"></canvas>
            </div>
            <div class="graph-card">
                <h4>Quizzes in this Chapter</h4>
                <canvas ref="quizChapterCanvas" class="graph-canvas"></canvas>
            </div>
        </div>
        <div id="quiz-list">
            <h3 class="section-title" style="margin-bottom: 1rem;">Quizzes in this Chapter</h3>
            <table class="chapter-table">
                <thead>
                    <tr>
                        <th>Quiz No</th>
                        <th>Quiz Name</th>
                        <th>Quiz id</th>
                        <th>Chapter id</th>
                        <th>Quiz Description</th>
                        <th>Timing (Min)</th>
                        <th>Premium</th>
                        <th>Status</th>
                        <th>Total Questions</th>

                    </tr>
                </thead>
                <tbody>
                    <tr v-for="(quiz, idx) in quizzes" :key="quiz.id">
                        <td>{{ idx + 1 }}</td>
                        <td>{{ quiz.name }}</td>
                        <td>
                            <router-link :to="`/admin-panel/Dashboard/QuizAnalytics/${quiz.id}`" class="chapter-link">{{ quiz.id }}</router-link>
                        </td>
                        <td>{{ quiz.chapterId }}</td>
                        <td>{{ quiz.description }}</td>
                        <td>{{ quiz.timing }}</td>
                        <td>{{ quiz.premium  }} | {{ quiz.price }}</td>
                        <td>{{ quiz.status }}</td>
                        <td>{{ quiz.totalQuestions }}</td>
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
    name: 'SearchChapter',
    data() {
        return {
            chapter: {},
            quizzes: [],
            defaultImg: 'https://via.placeholder.com/350x150?text=Chapter+Image',
            chartVisitors: null,
            chartQuizzes: null,
            vistorCnt: 0,
            userCnt: 0,
        };
    },
    methods: {
        getChapterImage(imageName) {
            return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
        },
        async fetchChapterDetails() {
            const chapterId = this.$route.params.chapterId;
            try {
                const response = await apiClient.get(`/admin/chapters/${chapterId}`);
                this.chapter = response.data.chapter || {};
                this.quizzes = response.data.quizzes || [];
                this.vistorCnt = response.data.visitor_count || 0;
                this.userCnt = response.data.user_count || 0;
                this.renderGraphs();
            } catch (error) {
                console.error('Error fetching chapter details:', error);
            }
        },
        renderGraphs() {
            if (this.chartVisitors) {
                this.chartVisitors.destroy();
            }
            if (this.chartQuizzes) {
                this.chartQuizzes.destroy();
            }
            const ctx1 = this.$refs.graphCanvas;
            if (ctx1) {
                this.chartVisitors = new Chart(ctx1, {
                    type: 'bar',
                    data: {
                        labels: ['Total Visitors', 'Total Users'],
                        datasets: [{
                            label: 'Visitors',
                            data: [this.vistorCnt, this.userCnt],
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
            const ctx2 = this.$refs.quizChapterCanvas;
            if (ctx2) {
                this.chartQuizzes = new Chart(ctx2, {
                    type: 'bar',
                    data: {
                        labels: this.quizzes.map(q => q.name),
                        datasets: [{
                            label: 'Timing (sec)',
                            data: this.quizzes.map(q => q.timing),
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
        '$route.params.chapterId': 'fetchChapterDetails'
    },
    mounted() {
        this.fetchChapterDetails();
      // Refresh every 1 second
    },
};
</script>

<style scoped>
/* Use the same styles as your subject details for consistency */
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