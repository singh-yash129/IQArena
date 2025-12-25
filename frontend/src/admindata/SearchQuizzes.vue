<template>
    <div id="details" class="details-container">
        <h3 class="section-title">
            Result: {{ Quiz.name || 'Quiz Details' }}
        </h3>
        <div id="other" class="subject-info">
            <div id="img-sec" class="subject-image">
                <img :src="getSubjectImage(Quiz.image)" alt="Subject Image" class="subject-img">
            </div>
            <div id="data" class="subject-data">
                <ul>
                    <li><strong>Quiz Name:</strong> {{ Quiz.name }}</li>
                    <li><strong>Quiz id:</strong> {{ Quiz.id }}</li>
                    <li><strong>Duration:</strong> {{ Quiz.timing }}</li>
                    <li><strong>Chapter id:</strong> {{ Quiz.chapterId }}</li>
                    <li><strong>Subject id:</strong> {{ Quiz.subjectId }}</li>
                    <li><strong>Quiz Premium:</strong> {{ Quiz.premium }}</li>
                    <li><strong>Quiz Price:</strong> {{ Quiz.price }}</li>
                    <li><strong>Quiz Status:</strong> {{ Quiz.status }}</li>
                    <li><strong>Quiz Descriptions:</strong> {{ Quiz.description }}</li>
                    <li><strong>Total Questions:</strong> {{ Quiz.totalQuestions }}</li>
                    <li><strong>Visitor Count:</strong> {{ Quiz.visitorCount }}</li>
                    <li><strong>Created At:</strong> {{ Quiz.createdAt }}</li>
                </ul>
            </div>
        </div>

        <div id="chapter-list">
            <h3 class="section-title" style="margin-bottom: 1rem;">Questions in this Quiz</h3>
            <table class="chapter-table">
                <thead>
                    <tr>
                        <th>Question No</th>
                        <th>Question Text</th>
                        <th>Options</th>
                        <th>Correct Option</th>
                        <th>Correct Answer</th>
                        <th>Question Type</th>
                        <th>Question Difficulty</th>
                        
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="(question, idx) in Quiz.questions" :key="question.id">
                        <td>{{ idx + 1 }}</td>
                        <td>{{ question.text }}</td>
                        <td>
                           {{ question.options }}
                        </td>
                        <td>{{ question.correctOption }}</td>
                        <td>{{ question.correctAnswer }}</td>
                        <td>{{ question.type }}</td>
                        <td>{{ question.difficulty }}</td>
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
  name: 'SearchQuizzes',
  data() {
    return {
      Quiz: {},
      questions: [],
      defaultImg: 'https://via.placeholder.com/350x150?text=Subject+Image',
    
     // Placeholder for user count
    };
  },
  methods: {
        getSubjectImage(imageName) {
      return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
    },
    async fetchQuizDetails() {
      const quizId = this.$route.params.quizId;
      try {
        const response = await apiClient.get(`/admin/quizzes/${quizId}`);
        this.Quiz = response.data.Quiz || {};
        this.questions = response.data.questions || [];
     
   // Call after data is ready
      } catch (error) {
        console.error('Error fetching quiz details:', error);
      }
    },
   
  },
    watch: {
            '$route.params.quizId': 'fetchQuizDetails',
        },
  mounted() {
    this.fetchQuizDetails();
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