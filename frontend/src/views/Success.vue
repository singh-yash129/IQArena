<template>
    <div class="success">
        <div id="head">
            <button class="btn btn-warning" @click="goHome">Home</button>
            <h5>{{ title }}</h5>
            <button class="btn btn-outline-secondary" @click="Print()"> <i class="fa-solid fa-print"></i> Print</button>
        </div>
        <div id="scs" style="background: linear-gradient(135deg, #e0ffe8 0%, #f8f9fa 100%); box-shadow: 0 8px 24px rgba(22, 211, 79, 0.15); border-left: 8px solid #16d34f;">
            <div id="score" style="text-align: center;">
            <h3 class="text-success" style="font-size: 2rem; letter-spacing: 2px; font-weight: 700; margin-bottom: 10px;">
                <i class="fa-solid fa-chart-simple" style="color: gold; margin-right: 8px; font-size: 28px;"></i>Your Score
            </h3>
            <div style="display: flex; justify-content: center; align-items: center; margin-bottom: 10px;">
                <span style="font-size: 60px; font-weight: bold; color: #16d34f; ">
                {{ summary.total_score }}
                </span>
                <span style="font-size: 70px; color: #222; font-weight: bold; margin: 0 18px;">/</span>
                <span style="font-size: 50px; color: #222; font-weight: bold;">{{ summary.max_score }}</span>
            </div>
            <p class="text-success" style="font-size: 1.2rem; font-weight: 500; margin-top: 8px;">
                <i class="fa-solid fa-star" style="color: #ffd700; margin-right: 6px;"></i>
                {{ summary.accuracy.toFixed(2) }}%
            </p>
            </div>
            <div id="message" style="text-align: center; margin-top: 20px;">
                <select name="attempt" id="attempt" v-model="selectedAttempt" @change="fetchResult">

                    <option v-for="(attempt, idx) in attempts" :key="idx" :value="idx">Attempt {{ attempts.length - idx }}</option>
                </select>
            <h1
                v-if="summary.max_score === 0"
                class="text-danger"
                style="display: flex; align-items: center; justify-content: center; font-size: 2.2rem; font-weight: 800; margin-bottom: 10px;"
            >
                <i class="fa-solid fa-times-circle" style="margin-right: 14px; font-size: 38px; color: #ff4d4d; text-shadow: 0 2px 8px #ffd6d6;"></i>
                Failed!
            </h1>
            <h1
                v-else-if="(summary.total_score / summary.max_score) * 100 < 70"
                class="text-danger"
                style="display: flex; align-items: center; justify-content: center; font-size: 2.2rem; font-weight: 800; margin-bottom: 10px;"
            >
                <i class="fa-solid fa-times-circle" style="margin-right: 14px; font-size: 38px; color: #ff4d4d; text-shadow: 0 2px 8px #ffd6d6;"></i>
                Failed!
            </h1>
            <h1
                v-else
                class="text-success"
                style="display: flex; align-items: center; justify-content: center; font-size: 2.2rem; font-weight: 800; margin-bottom: 10px;"
            >
                <i class="fa-solid fa-check-circle" style="margin-right: 14px; font-size: 38px; color: #16d34f; text-shadow: 0 2px 8px #b7f7c7;"></i>
                Success!
            </h1>
            <p
                v-if="summary.max_score === 0 || (summary.total_score / summary.max_score) * 100 < 70"
                class="text-danger"
                style="font-size: 1.1rem; font-weight: 500; margin-bottom: 4px;"
            >
                <i class="fa-solid fa-medal" style="color: #ff4d4d; margin-right: 6px;"></i>
                You did not pass the quiz. Please try again!
            </p>
            <p
                v-else
                class="text-success"
                style="font-size: 1.1rem; font-weight: 500; margin-bottom: 4px;"
            >
                <i class="fa-solid fa-medal" style="color: #16d34f; margin-right: 6px;"></i>
                You have successfully passed the quiz.
            </p>
            <p class="text-success" style="font-size: 1rem; font-weight: 400;">
                <i class="fa-solid fa-heart" style="color: #ff4d4d; margin-right: 6px;"></i>
                Thank you for using our service!
            </p>
            </div>
            <div id="img" style="display: flex; justify-content: center; align-items: center; margin-top: 20px;">
            <img
                :src="summary.max_score === 0 ? fail : ((summary.total_score / summary.max_score) * 100 < 70 ? fail : pass)"
                :alt="summary.max_score === 0 || ((summary.total_score / summary.max_score) * 100 < 70) ? 'Fail Image' : 'Success Image'"
                style="width: 170px; height: 170px; border-radius: 50%; box-shadow: 0 8px 24px rgba(22, 211, 79, 0.18); border: 4px solid #16d34f; object-fit: cover; background: linear-gradient(135deg, #b7f7c7 0%, #e0ffe8 100%);"
            >
            </div>
        </div>
        <div id="performance">
            <h3 class="text-success" style="text-align: center; font-size: 1.8rem; font-weight: 700; margin-top: 20px;">
                Performance Analysis
            </h3>
            <p class="text-success" style="text-align: center; font-size: 1.1rem; font-weight: 500; margin-top: 10px;">
                Your performance has been analyzed and you have shown great potential in modern application development.
            </p>
        <div id="progress-bars">
                <div id="progress-item">
                    <div style="display: flex; justify-content: space-between; align-items: center; ">
                        <p>Skipped</p>
                        <p>{{ summary.skipped }}/{{ summary.total_questions }}</p>
                    </div>
                    <div class="progress-bar" style="height: 12px; background: #e9ecef; border-radius: 6px; overflow: hidden;">
                        <div class="progress-fill" :style="{width: skippedPercent + '%', background: '#ffc107', height: '100%'}"></div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; ">
                        <p>Mark Skipped:</p>
                        <p>{{ skippedMarks }}/{{ summary.max_score }}</p>
                    </div>
                </div>
                <div id="progress-item">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <p>Correct</p>
                        <p>{{ summary.correct }}/{{ summary.total_questions }}</p>
                    </div>
                    <div class="progress-bar" style="height: 12px; background: #e9ecef; border-radius: 6px; overflow: hidden;">
                        <div class="progress-fill" :style="{width: correctPercent + '%', background: '#16d34f', height: '100%'}"></div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <p>Mark Obtained:</p>
                        <p>{{ summary.total_score }}/{{ summary.max_score }}</p>
                    </div>
                </div>
                <div id="progress-item">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <p>Incorrect</p>
                        <p>{{ summary.incorrect }}/{{ summary.total_questions }}</p>
                    </div>
                    <div class="progress-bar" style="height: 12px; background: #e9ecef; border-radius: 6px; overflow: hidden;">
                        <div class="progress-fill" :style="{width: incorrectPercent + '%', background: '#ff4d4d', height: '100%'}"></div>
                    </div>
                    <div style="display: flex; justify-content: space-between; align-items: center; ">
                        <p>Mark Lost:</p>
                        <p>{{ lostMarks }}/{{ summary.max_score }}</p>
                    </div>
                </div>
                <div id="progress-item">
                    <div style="display: flex; justify-content: space-between; align-items: center;margin-bottom: 10px;">
                        <p>Accuracy</p>
                        <p>{{ summary.accuracy.toFixed(2) }}%</p>
                    </div>
                    <div class="progress-bar" style="height: 12px; background: #e9ecef; border-radius: 6px; overflow: hidden;">
                        <div class="progress-fill" :style="{width: summary.accuracy + '%', background: '#16d34f', height: '100%'}"></div>
                    </div>
                </div>
                <div id="progress-item">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                        <p>Completed</p>
                        <p>{{ completedPercent }}%</p>
                    </div>
                    <div class="progress-bar" style="height: 12px; background: #e9ecef; border-radius: 6px; overflow: hidden;">
                        <div class="progress-fill" :style="{width: completedPercent + '%', background: '#16d34f', height: '100%'}"></div>
                    </div>
                </div>
                <div id="progress-item">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                        <p>Time Taken</p>
                        <p>{{ formattedTime }} / {{ formatMinutes }}</p>
                    </div>
                    <div class="progress-bar" style="height: 12px; background: #e9ecef; border-radius: 6px; overflow: hidden;">
                        <div class="progress-fill" :style="{width: formatTimeBar + '%', background: '#16d34f', height: '100%'}"></div>
                    </div>
                </div>
        </div>

    </div>
        <div id="line-graph" >
          <canvas id="lineChart"></canvas>
        </div>
        <div id="question-Analysis">
            <h3 class="text-success" style="text-align: center; font-size: 1.8rem; font-weight: 700; margin-top: 20px;">
                Question Analysis
            </h3>
            <p class="text-success" style="text-align: center; font-size: 1.1rem; font-weight: 500; margin-top: 10px;">
                Your answers have been analyzed and you have shown a good understanding of modern application development concepts.
            </p>
            <table>
                <thead>
                    <tr><th>Question</th><th>Your Answer</th><th>Correct Answer</th><th>Time Taken</th><th>Question Type</th><th>Score</th></tr>
                </thead>
                <tbody>
                    <tr v-for="(q, idx) in results" :key="idx">
                        <td>{{ q.question }}</td>
                        <td>
                            <span v-if="Array.isArray(q.your_answer)">
                                {{ q.your_answer.join(', ') }}
                            </span>
                            <span v-else>
                                {{ q.your_answer }}
                            </span>
                        </td>
                        <td>{{ q.correct_answer }}</td>
                        <td>{{ formatSeconds(q.time_taken) }}</td>
                        <td>{{ q.question_type }}</td>
                        <td>{{ q.score }}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>
<script>
import pass from '@/assets/passed_431923.png'
import fail from '@/assets/fail_1770579.png'
import apiClient from '../api';
import { Chart as ChartJS, Title, Tooltip, Legend, LineElement, PointElement,
    LinearScale, CategoryScale } from 'chart.js';
ChartJS.register(Title, Tooltip, Legend, LineElement, PointElement, LinearScale, CategoryScale);

export default {
    data() {
        return {
            pass,
            fail,
            summary: {
                correct: 0,
                incorrect: 0,
                skipped: 0,
                total_questions: 0,
                total_time_taken: 0,
                total_score: 0,
                max_score: 0,
                accuracy: 0
            },
            results: [],
            attempts: [],
            selectedAttempt: 0,
            quiz_id: '',
            user_id: '',
            title:'',
            duration: 0,
        }
    },
    mounted() {
        this.fetchResult();
    },

        computed: {
    correctPercent() {
        return this.summary.total_questions ? Math.round((this.summary.correct / this.summary.total_questions) * 100) : 0;
    },
    incorrectPercent() {
        return this.summary.total_questions ? Math.round((this.summary.incorrect / this.summary.total_questions) * 100) : 0;
    },
    skippedPercent() {
        return this.summary.total_questions ? Math.round((this.summary.skipped / this.summary.total_questions) * 100) : 0;
    },
    completedPercent() {
        // Only correct + incorrect, not skipped
        const attempted = this.summary.correct + this.summary.incorrect;
        return this.summary.total_questions ? Math.round((attempted / this.summary.total_questions) * 100) : 0;
    },
    skippedMarks() {
        // Only skipped questions
        return this.summary.skipped * (this.summary.max_score / this.summary.total_questions);

    },
    lostMarks() {
        // Only incorrect questions (not skipped)
        return this.summary.incorrect * (this.summary.max_score / this.summary.total_questions);
    },
    timeTakenPercent() {
        // Compare time taken to duration
        if (!this.duration || !this.summary.total_time_taken) return 0;
        return Math.min(100, Math.round((this.summary.total_time_taken / this.duration) * 100));
    },
    formattedTime() {
        // Format total_time_taken
        return this.formatSeconds(this.summary.total_time_taken);
    },
    formatMinutes() {
        return this.formatMin(this.duration);
    },
formatTimeBar() {
    // duration is in minutes, convert to seconds
    const totalDurationSeconds = this.duration * 60;
    return totalDurationSeconds ? Math.min(100, Math.round((this.summary.total_time_taken / totalDurationSeconds) * 100)) : 0;
},

    },
    // Mark
    methods: {
        Print() {
            window.print();
        },
        goHome() {
            this.$router.push({ name: 'Dashboard' , params: { username: this.$route.params.username } });
        },
         updateDisplayedAttempt() {
            if (!this.attempts.length) return;

            const attempt = this.attempts[this.selectedAttempt];

            if (attempt) {
                this.summary = attempt.summary;
                this.results = attempt.results;
                // Use $nextTick to ensure the DOM is updated before rendering the chart
                this.$nextTick(() => {
                    this.renderLineChart();
                });
            }
        },
        
        async fetchResult() {
            const username = this.$route.params.username;
            const quiz_id = this.$route.params.quizId;
            try {
            const res = await apiClient.get(`/quiz/user/${username}/quiz/${quiz_id}/result`);
            const data = res.data;
            if (data.record && Array.isArray(data.record)) {
                // Sort attempts by summary.Date (newest first)
                this.attempts = data.record.sort((a, b) => {
                const dateA = new Date(a.summary.Date);
                const dateB = new Date(b.summary.Date);
                return dateB - dateA;
                });
                // If selectedAttempt is out of bounds, reset to 0
                if (this.selectedAttempt < 0 || this.selectedAttempt >= this.attempts.length) {
                this.selectedAttempt = 0;
                }
                const attempt = this.attempts[this.selectedAttempt] || this.attempts[0];
                this.quiz_id = data.quiz_id;
                this.user_id = data.user_id;
                this.title = data.quiz_title;
                this.duration = data.duration;
                if (attempt) {
                this.summary = attempt.summary;
                this.results = attempt.results;
                this.$nextTick(() => this.renderLineChart());
                }
            }
            } catch (e) {
            // handle error
            }
        },
        renderLineChart() {
            const ctx = document.getElementById('lineChart').getContext('2d');
            if (this._chart) {
                this._chart.destroy();
            }
            this._chart = new ChartJS(ctx, {
                type: 'line',
                data: {
                    labels: ['Skipped', 'Correct', 'Incorrect', 'Accuracy', 'Completed', 'Time Taken'],
                    datasets: [{
                        label: 'Performance Metrics (%)',
                        data: [
                            this.skippedPercent,
                            this.correctPercent,
                            this.incorrectPercent,
                            this.summary.accuracy,
                            this.completedPercent,
                            this.timeTakenPercent,
                        ],
                        borderColor: '#16d34f',
                        backgroundColor: 'rgba(22, 211, 79, 0.2)',
                        pointStyle: 'circle',
                        pointRadius: 10,
                        pointBorderWidth: 4,
                        pointBorderColor: '#16d34f',
                        pointBackgroundColor: '#b7f7c7',
                        pointHoverRadius: 14,
                        tension: 0.4,
                        fill: true,
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {
                            display: false,
                           
                        },
                        title: {
                            display: true,
                            text: `Performance Analysis - Attempt ${this.attempts.length - this.selectedAttempt}`,
                            font: {
                                size: 20,
                                weight: 'bold',
                            },
                        },
                        scales: {
                            y: {
                                beginAtZero: true,
                                max: 100,
                                ticks: {
                                    stepSize: 10,
                                    callback: (value) => `${value}%`
                                }
                            },
                            x: {
                                ticks: {
                                    font: {
                                        size: 14,
                                        weight: 'bold',
                                    }
                                }
                            }
                        }
                    }
                }
            });
        },
        formatSeconds(sec) {
            if (!sec || isNaN(sec)) return '00:00:00';
            const h = Math.floor(sec / 3600);
            const m = Math.floor((sec % 3600) / 60);
            const s = sec % 60;
            return [h, m, s].map(v => String(v).padStart(2, '0')).join(':');
        },
        formatMin(min) {
            if (!min || isNaN(min)) return '00:00:00';
            const h = Math.floor(min / 60);
            const m = min % 60;
            const s = 0; // seconds are always 0 in this case
            return [h, m, s].map(v => String(v).padStart(2, '0')).join(':');

        }
    }
}
</script>
<style scoped>
canvas{
    width: 100% !important;
    height: 350px !important;
}
#line-graph {
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 20px;
    max-height: 400px;
    padding: 20px;
    background-color: #f8f9fa;
    border-radius: 20px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

#progress-bars {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    margin: 20px;
    padding: 10px;
    background-color: #f8f9fa;
    border-radius: 20px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
#progress-item {
    border: 1px solid #dee2e6;
    border-left: 4px solid #16add3;
    display: flex;
    flex-direction: column;
    width: 100%;
    justify-content: space-around;
    max-width: 500px;
    background-color: #ffffff;
    border-radius: 10px;
    padding: 15px;
    gap: 2px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}
#progress-item p {
    margin-top: 0px;
    margin-bottom: 0px;
    
  
}
.progress-bar {
  margin-top: 10px;
  margin-bottom: 10px;
}
#question-Analysis {
    margin: 20px;
    padding: 20px;
    background-color: #f8f9fa;
    border-radius: 20px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
#attempt {
    margin: 10px;
    padding: 5px;
    border-radius: 5px;
    border: 1px solid #ccc;
    background-color: #a5e8bc;
    font-size: 16px;
    color: #333;
    width: 100%;
    cursor: pointer;
    transition: background-color 0.3s ease;
    font-weight: bold;
    text-align: center;
}
#question-Analysis table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 20px;
    font-size: 1rem;
    color: #333;
    border: 1px solid #dee2e6;

}
#question-Analysis th, #question-Analysis td {
    border: 1px solid #dee2e6;
    padding: 12px;
}
#question-Analysis td {
    padding: 12px;
    text-align: left;
    border-bottom: 1px solid #dee2e6;
}
#question-Analysis tr:hover {
    background-color: #ced6d0;
}
#question-Analysis th {
    background-color: #f1f1f1;
    text-align: center;
    font-weight: bold;
    padding: 12px;
    border-bottom: 2px solid #dee2e6;
}
#head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px;
    border-radius: 20px;
    border-bottom: 3px solid #16d34f;
    background-color: #f8f9fa;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
#scs {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 30px ;

    background-color:hsl(0, 0%, 95%);
    border-radius: 20px;
    border: 1px solid #16d34f;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    margin: 20px;
    border-left: 6px solid #16d34f;
}
</style>