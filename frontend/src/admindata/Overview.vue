<template>
    <div class="overview-layout">
        <main class="overview-container">
            <header class="overview-header">
                <h1>Student Overview</h1>
                <button class="print-btn" @click="printPage">🖨️ Print Full Page</button>
            </header>

            <section class="stats-cards">
                <div class="stat-card">
                    <h3>Average Score</h3>
                    <p>{{ averageScore }}</p>
                </div>
                <div class="stat-card">
                    <h3>Highest Score</h3>
                    <p>{{ highScore }}</p>
                </div>
            </section>

            <section class="tables-section">
                <!-- Profile Table -->
                <div class="table-card decorated-card" id="profile">
                    <div class="card-header">
                        <h2>👤 Profile</h2>
                        <button class="export-btn" @click="exportCSV(profileDataList, 'profile.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Email</th>
                                <th>Subscription</th>
                                <th>Account Created</th>
                                <th>First Name</th>
                                <th>Last Name</th>
                                <th>DOB</th>
                                <th>Gender</th>
                                <th>Profile Picture</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="user in profileDataList" :key="user.id">
                                <td>{{ user.username }}</td>
                                <td>{{ user.email_id }}</td>
                                <td>{{ user.subscription }}</td>
                                <td>{{ user.account_creation_date }}</td>
                                <td>{{ user.first_name }}</td>
                                <td>{{ user.last_name }}</td>
                                <td>{{ user.date_of_birth }}</td>
                                <td>{{ user.gender }}</td>
                                <td>
                                    <img :src="user.profile_picture" alt="Profile Picture" v-if="user.profile_picture" style="width:40px;height:40px;border-radius:50%;" />
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Communications Table -->
                <div class="table-card decorated-card" id="communications">
                    <div class="card-header">
                        <h2>📞 Communications</h2>
                        <button class="export-btn" @click="exportCSV(communicationsDataList, 'communications.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Primary Phone</th>
                                <th>Primary Email</th>
                                <th>Secondary Phone</th>
                                <th>Secondary Email</th>
                                <th>Preferred Mobile</th>
                                <th>Preferred Email</th>
                                <th>Country Code</th>
                                <th>Alt Country Code</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="user in communicationsDataList" :key="user.id">
                                <td>{{ user.username }}</td>
                                <td>{{ user.primary_phone_number }}</td>
                                <td>{{ user.primary_email_id }}</td>
                                <td>{{ user.secondary_phone_number }}</td>
                                <td>{{ user.secondary_email_id }}</td>
                                <td>{{ user.preferred_Mobile_of_communication }}</td>
                                <td>{{ user.preferred_email_of_communication }}</td>
                                <td>{{ user.country_code }}</td>
                                <td>{{ user.alt_country_code }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Education Table -->
                <div class="table-card decorated-card" id="education">
                    <div class="card-header">
                        <h2>🎓 Education</h2>
                        <button class="export-btn" @click="exportCSV(educationDataList, 'education.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Level</th>
                                <th>Stream</th>
                                <th>Institute</th>
                                <th>Start Date</th>
                                <th>End Date</th>
                                <th>Percentage</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="user in educationDataList" :key="user.id">
                                <td>{{ user.username }}</td>
                                <td>{{ user.education_level }}</td>
                                <td>{{ user.education_stream }}</td>
                                <td>{{ user.education_institute }}</td>
                                <td>{{ user.education_start_date }}</td>
                                <td>{{ user.education_end_date }}</td>
                                <td>{{ user.education_percentage }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Quiz Records Table -->
                <div class="table-card decorated-card" id="quiz-records">
                    <div class="card-header">
                        <h2>📝 Quiz Records</h2>
                        <button class="export-btn" @click="exportCSV(quizRecords, 'quiz_records.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Quiz Name</th>
                                <th>Date</th>
                                <th>Score</th>
                                <th>Max Score</th>
                                <th>Correct</th>
                                <th>Wrong</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="rec in quizRecords" :key="rec.quiz_id + '-' + rec.username">
                                <td>{{ rec.username }}</td>
                                <td>{{ rec.quiz_name }}</td>
                                <td>{{ rec.date }}</td>
                                <td>{{ rec.score }}</td>
                                <td>{{ rec.max_score }}</td>
                                <td>{{ rec.correct_answers }}</td>
                                <td>{{ rec.wrong_answers }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Points Table -->
                <div class="table-card decorated-card" id="points">
                    <div class="card-header">
                        <h2>⭐ Points</h2>
                        <button class="export-btn" @click="exportCSV(pointsDataList, 'points.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Total Points</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="user in pointsDataList" :key="user.id">
                                <td>{{ user.username }}</td>
                                <td>{{ user.total_points }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Badges Table -->
                <div class="table-card decorated-card" id="badges">
                    <div class="card-header">
                        <h2>🏅 Badges</h2>
                        <button class="export-btn" @click="exportCSV(badgesDataList, 'badges.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Badge Name</th>
                                <th>Description</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="badge in badgesDataList" :key="badge.badge_id + '-' + badge.username">
                                <td>{{ badge.username }}</td>
                                <td>{{ badge.badge_name }}</td>
                                <td>{{ badge.badge_description }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Level Table -->
                <div class="table-card decorated-card" id="level">
                    <div class="card-header">
                        <h2>📈 Level</h2>
                        <button class="export-btn" @click="exportCSV(levelDataList, 'level.csv')">⬇️ Export CSV</button>
                    </div>
                    <table>
                        <thead>
                            <tr>
                                <th>Username</th>
                                <th>Level Name</th>
                                <th>Description</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="user in levelDataList" :key="user.id">
                                <td>{{ user.username }}</td>
                                <td>{{ user.level_name }}</td>
                                <td>{{ user.level_description }}</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                <div class="card table-card">
      <div class="card-header">
      <h3><i class="fas fa-trophy"></i> Quiz Rank Analysis</h3>
      <div class="select-group">
        <label>Choose a Quiz:</label>
        <select v-model="selectedQuizId" @change="updateQuiz">
        <option v-for="quiz in quizzes" :key="quiz.id" :value="quiz.id">{{ quiz.name }}</option>
        </select>
      </div>
      <div class="export-btn-group">
        <button class="export-btn" @click="exportCSV(quizRankData, 'quiz_rank.csv')">⬇️ Export CSV</button>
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
        <div class="card table-card">
      <div class="card-header">
        <h3><i class="fas fa-globe"></i> Global Rank Data</h3>
        <button class="export-btn" @click="exportCSV(globalRankData, 'global_rank.csv')">⬇️ Export CSV</button>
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

            </section>
        </main>
    </div>
</template>

<script>
import apiClient from '../api';
export default {
    name: "Overview",
    data() {
        return {
            profileDataList: [],
            communicationsDataList: [],
            educationDataList: [],
            quizRecords: [],
            pointsDataList: [],
            badgesDataList: [],
            levelDataList: [],
            averageScore: 0,
            highScore: 0,
            quizzes: [],
            quizRankData: [],
            globalRankData: [],
        };
    },
    methods: {
        printPage() {
            window.print();
        },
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

        fetchOverviewData() {
            apiClient.get('/admin/overview')
                .then(response => {
                    const data = response.data;
                    this.profileDataList = data.profileDataList;
                    this.communicationsDataList = data.communicationsDataList;
                    this.educationDataList = data.educationDataList;
                    this.quizRecords = data.quizRecords;
                    this.pointsDataList = data.pointsDataList;
                    this.badgesDataList = data.badgesDataList;
                    this.levelDataList = data.levelDataList;
                    this.averageScore = data.averageScore;
                    this.highScore = data.highScore;
    
                })
                .catch(error => {
                    console.error("Error fetching overview data:", error);
                });
        },
            updateQuiz() {
      this.quizRankData = this.quizRankDataAll[this.selectedQuizId] || [];
    },
    async fetchQuizzes() {
      try {
      const res = await apiClient.get("/admin/quizzes");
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
      const res = await apiClient.get("/admin/global-rank");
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
      const res = await apiClient.get("/admin/quiz-rank");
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
      },

        exportCSV(data, filename) {
            if (!data.length) return;

            // Flatten nested arrays/objects for quizRankData and globalRankData
            let processedData = data.map(row => {
                let newRow = { ...row };
                // Flatten badges array to comma-separated string if present
                if (Array.isArray(newRow.badges)) {
                    newRow.badges = newRow.badges.join(", ");
                }
                // Flatten avatar if it's an object (optional, depending on your data)
                if (typeof newRow.avatar === "object" && newRow.avatar !== null) {
                    newRow.avatar = newRow.avatar.url || "";
                }
                return newRow;
            });

            const replacer = (key, value) => (value === null ? "" : value);
            const header = Object.keys(processedData[0]);
            const csv = [
                header.join(","),
                ...processedData.map(row =>
                    header.map(fieldName => JSON.stringify(row[fieldName], replacer)).join(",")
                ),
            ].join("\r\n");

            const blob = new Blob([csv], { type: "text/csv" });
            const link = document.createElement("a");
            link.href = URL.createObjectURL(blob);
            link.download = filename;
            link.click();
            URL.revokeObjectURL(link.href);
        },
    },
    // You should fetch and populate the lists in mounted() or via props
    async mounted() {
        await this.fetchOverviewData();
        await this.fetchQuizzes();
        await this.fetchGlobalRankData();
        await this.fetchQuizRankDataAll();
        // Set initial quiz rank data based on the first quiz
        if (this.quizzes.length) {
            this.selectedQuizId = this.quizzes[0].id;
            this.updateQuiz();
        }
        
    },
    watch: {
    selectedQuizId() {
      this.updateQuiz();
    }
    },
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
.overview-layout {
    display: block;
    min-height: 100vh;
    background: #f7f8fa;
}
/* .sidebar styles can be removed if not used */
.overview-container {
    padding: 2rem 3rem;
}
.overview-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2rem;
}
.print-btn {
    background: #eebbc3;
    color: #232946;
    border: none;
    padding: 0.6rem 1.2rem;
    border-radius: 6px;
    font-size: 1rem;
    cursor: pointer;
    transition: background 0.2s;
}
.print-btn:hover {
    background: #ffd6e0;
}
.stats-cards {
    display: flex;
    gap: 2rem;
    margin-bottom: 2rem;
}
.stat-card {
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 2px 8px #23294622;
    padding: 1.5rem 2rem;
    flex: 1;
    text-align: center;
}
.stat-card h3 {
    margin-bottom: 0.5rem;
    color: #232946;
}
.stat-card p {
    font-size: 2rem;
    font-weight: bold;
    color: #eebbc3;
}
.tables-section {
    display: flex;
    flex-direction: column;
    gap: 2rem;
}
.table-card {
    background: #fff;
    border-radius: 10px;
    box-shadow: 0 2px 8px #23294622;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}
.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
}
.export-btn {
    background: #232946;
    color: #fff;
    border: none;
    padding: 0.4rem 1rem;
    border-radius: 5px;
    cursor: pointer;
    font-size: 0.95rem;
    transition: background 0.2s;
}
.export-btn:hover {
    background: #eebbc3;
    color: #232946;
}
.profile-pic {
    display: flex;
    justify-content: center;
    margin-bottom: 1rem;
}
.profile-pic img {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #eebbc3;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 0.5rem;
}
th, td {
    border: 1px solid #eaeaea;
    padding: 0.6rem 0.8rem;
    text-align: left;
}
th {
    background: #f0f1f6;
    color: #232946;
}
tbody tr:nth-child(even) {
    background: #f7f8fa;
}
@media (max-width: 1100px) {
    .overview-container {
        padding: 2rem 1rem;
    }
    .stats-cards {
        flex-direction: column;
    }
}
</style>
