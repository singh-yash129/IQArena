<template>
  <div id="card"
    style="background: linear-gradient(90deg, #6a89cc 0%, #b8e994 100%); color: black; text-align: center; padding: 32px 20px; margin-bottom: 30px; box-shadow: 0 8px 24px rgba(106,137,204,0.15); border-radius: 18px;display: block;">
    <h2 style="font-size: 2.2rem; font-weight: bold; margin-bottom: 12px; letter-spacing: 1px;text-align: left;">
      👋 Welcome to Your Dashboard!
    </h2>
    <div id="data" style="font-size: 1.15rem; margin-top: 10px;">
      <p style="margin-bottom: 8px;">
        Discover your <span style="color: #3867d6; font-weight: bold;">personal details</span>, 
        <span style="color: #38ada9; font-weight: bold;">contribution graph</span>, and <span
          style="color: #f6b93b; font-weight: bold;">quiz history</span> all in one place.
      </p>
      <p style="margin-bottom: 0;">
        Dive into each section below to <span style="color: #b71540; font-weight: bold;">track your progress</span> and
        <span style="color: #60a3bc; font-weight: bold;">unlock new achievements</span>!
      </p>
      <p>
        <strong>Note:</strong> This dashboard is designed to give you a comprehensive view of your learning journey.
        Explore and enjoy!
      </p>
    </div>
  </div>
  <div id="card" v-if="!personal.name || !personal.college || !personal.mobile_number" style="background: linear-gradient(90deg, #ffaf7b 0%, #d76d77 100%);
             color: #fff;
             display: flex;
             align-items: center;
             justify-content: space-between;
             padding: 32px 24px;
             margin-bottom: 30px;
             box-shadow: 0 8px 24px rgba(215,109,119,0.15);
             border-radius: 18px;
             position: relative;">
    <div style="flex: 1;">
      <h2 style="font-size: 2.2rem; font-weight: bold; margin-bottom: 12px; letter-spacing: 1px; text-align: left;">
        <i class="fas fa-exclamation-triangle" style="color: #fff200; margin-right: 10px;"></i>
        Profile Incomplete!
      </h2>
      <p style="font-size: 1.15rem; margin-bottom: 8px;">
        <span style="color: #fff200; font-weight: bold;">Your profile is not set up yet.</span>
        Please complete your personal details to unlock your dashboard features.
      </p>
      <ul style="margin-left: 20px; font-size: 1rem;">
        <li v-if="!personal.name"><i class="fas fa-user" style="color: #fff200; margin-right: 6px;"></i> Name missing
        </li>
        <li v-if="!personal.college"><i class="fas fa-university" style="color: #fff200; margin-right: 6px;"></i>
          College missing</li>
        <li v-if="!personal.mobile_number"><i class="fas fa-mobile-alt" style="color: #fff200; margin-right: 6px;"></i>
          Mobile number missing</li>
      </ul>
      <p style="margin-top: 16px;">
        <strong>Tip:</strong> Click on <span style="color: #fff200;">Edit Profile</span> to update your information and
        start tracking your progress!
      </p>
    </div>
  </div>
  <div id="card" v-else class="profile-card-adv">
    <div id="pic" class="profile-pic-adv">
      <img :src="personal.profile_picture" alt="">
      <p><strong>{{ personal.name }} </strong></p>
      <span class="badge badge-level" :style="{background: levelColor(personal.level)}">
        <i class="fas fa-layer-group"></i> {{ personal.level }}
      </span>
    </div>
    <div id="details" class="profile-details-adv">
      <p><b><i class="fas fa-birthday-cake"></i> DOB</b>: {{ personal.dob }}</p>
      <p><b><i class="fas fa-mobile-alt"></i> Mobile</b>: {{ personal.country_code }} {{ personal.mobile_number || '' }}</p>
      <p><b><i class="fas fa-envelope"></i> Email</b>: {{ personal.email }}</p>
      <p><b><i class="fas fa-university"></i> College</b>: {{ personal.college }}</p>
      <p><b><i class="fas fa-code-branch"></i> Branch</b>: {{ personal.branch }}</p>
    </div>
    <div id="other" class="profile-stats-adv">
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`Your Rank is ${personal.rank}`">
        <i class="fas fa-trophy stat-icon gold"></i>
        <span class="stat-label">Rank</span>
        <span class="stat-value">{{ personal.rank }}</span>
      </div>
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`Your Points are ${personal.point}`">
        <i class="fas fa-star stat-icon yellow"></i>
        <span class="stat-label">Points</span>
        <span class="stat-value">{{ personal.point }}</span>
      </div>
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`You have ${personal.badges} Badges`">
        <i class="fas fa-award stat-icon blue"></i>
        <span class="stat-label">Badges</span>
        <span class="stat-value">{{ personal.badges }}</span>
      </div>
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`You have completed ${personal.quiz} Quizzes`">
        <i class="fas fa-check-circle stat-icon green"></i>
        <span class="stat-label">Quizzes</span>
        <span class="stat-value">{{ personal.quiz }}</span>
      </div>
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`You have attempted ${personal.question} Questions`">
        <i class="fas fa-question-circle stat-icon purple"></i>
        <span class="stat-label">Questions</span>
        <span class="stat-value">{{ personal.question }}</span>
      </div>
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`Correct: ${personal.correct}`">
        <i class="fas fa-check stat-icon green"></i>
        <span class="stat-label">Correct</span>
        <span class="stat-value">{{ personal.correct }}</span>
      </div>
      <div class="stat-card" data-bs-toggle="tooltip" data-bs-placement="top" :data-bs-title="`Incorrect: ${personal.incorrect}`">
        <i class="fas fa-times stat-icon red"></i>
        <span class="stat-label">Incorrect</span>
        <span class="stat-value">{{ personal.incorrect }}</span>
      </div>
    </div>
  </div>

  <div id="card" class="contribution-card-adv">
    <div style="display: flex;align-items: center;justify-content: flex-start;gap: 20px; margin-bottom: 10px;">
      <h3 style="font-weight: bold; font-size: 1.5rem; color: #3a7bd5; display: flex; align-items: center;gap: 10px;"><i class="fas fa-chart-line"></i>Contribution Overview</h3>
     </div>
    <div class="bx">
      <div class="contribution-graph-adv">
        <div class="months">
          <span v-for="(month, index) in months" :key="index" :style="{ gridColumnStart: monthStart[index] }"
            class="month-label">
            {{ month }}
          </span>
        </div>
        <div class="grid">
          <div class="week" v-for="(week, weekIndex) in gridData" :key="weekIndex">
            <div v-for="(day, dayIndex) in week" :key="dayIndex" :class="['day', getIntensityClass(day.quizAttempted)]"
              :title="getTooltipText(day)">
              <span v-if="day.quizAttempted > 0" class="dot"></span>
            </div>
          </div>
        </div>
      </div>
      <div class="legend-adv">
        <span>Less</span>
        <span class="day none"></span>
        <span class="day low"></span>
        <span class="day medium"></span>
        <span class="day high"></span>
        <span>More</span>
      </div>
    </div>
  </div>

  <div id="card" class="quiz-history-adv">
    <div style="display: flex; align-items: center; justify-content: flex-start; gap: 20px; margin-bottom: 10px;">
        <h4 style="font-weight: bold; font-size: 1.5rem; color: #3a7bd5; display: flex;align-items: center;gap: 10px;"><i class="fas fa-history" ></i>Quiz Attempt History</h4>
    </div>
    <div id="history" style="display: flex; flex-wrap: wrap; gap: 12px; justify-content: space-between">
      <div v-for="(item, index) in displayedItems" :key="index" style="transition: transform 0.2s;">
        <div class="card quiz-history-card-adv">
          <img :src="getSubjectImage(item.image)" class="card-img-top" alt="..."
            style="height: 160px; object-fit: cover; border-bottom: 2px solid #3a7bd5;">
          <div class="card-body" style="padding: 18px 16px;">
            <h5 class="card-title"
              style="text-align: center; font-size: 1.3rem; font-weight: bold; color: #3a7bd5; margin-bottom: 10px;">{{
              item.title }}</h5>
            <div class="btn-group" role="group" aria-label="Basic mixed styles example" style="display: flex; justify-content: center">
              <button type="button" class="btn btn-info" @click="viewQuiz(item.user_id, item.quiz_id)"><i class="fas fa-eye" style="margin-right: 5px;"></i>  View</button>
              <button type="button" class="btn btn-light" @click="reattemptQuiz(item.user_id, item.quiz_id)"><i class="fas fa-redo" style="margin-right: 5px;"></i> Reattempt</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div style="align-self: flex-end; gap: 10px; display: flex; align-items: center; margin-top: 10px;">
      <button v-if="items.length > 4" @click="toggleShowMore"
        style="padding: 8px 18px; border-radius: 20px; cursor: pointer; background: linear-gradient(90deg, #3a7bd5 0%, #cfdef3 100%); color: #fff; font-weight: bold; border: 1 px solid; box-shadow: 0 2px 8px rgba(67,198,172,0.12); transition: background 0.2s;">
        {{ isExpanded ? 'Show less' : 'Show more' }}
      </button>
    </div>
  </div>
</template>

<script>
import apiClient from "../api";

export default {
  name: "UserDashboard",
  data() {
    return {
      isExpanded: false,
      items: [],
      years: [2025, 2026, 2027, 2028, 2029, 2030],
      selectedYear: 2025,
      months: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
      monthDays: [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31],
      monthStart: [],
      personal: {
        name: "",
        dob: "",
        country_code: "",
        mobile_number: "",
        email: "",
        college: "",
        branch: "",
        rank: 0,
        point: 0,
        level: "",
        badges: 0,
        quiz: 0,
        question: 0,
        correct: 0,
        incorrect: 0,
        profile_picture: "",
      },
      gridData: [],
        };
      },
      computed: {
        displayedItems() {
      return this.isExpanded ? this.items : this.items.slice(0, 4);
        }
      },
      mounted() {
        this.fetchGridData(); // Fetch real grid data from API
        const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
        [...tooltipTriggerList].forEach(el => new bootstrap.Tooltip(el));
        this.fetchData();
      },
      methods: {
        viewQuiz(username, quizId) {
      this.$router.push({ name: 'Success', params: { "username": username, "quizId": quizId } });
        },
        
        reattemptQuiz(username, quizId) {
      this.$router.push({ name: 'QuizStartting', params: { "username": username, "quizId": quizId } });
        },
        getSubjectImage(imageName) {
      return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
        },
        toggleShowMore() {
      this.isExpanded = !this.isExpanded;
        },
        async fetchData() {
      try {
        const response = await apiClient.get("/user/dashboard/data");
        this.personal = { ...response.data.personal };
        this.items = response.data.items || [];
        this.$nextTick(() => {
          const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
          [...tooltipTriggerList].forEach(el => new bootstrap.Tooltip(el));
        });
      } catch (error) {
        console.error("Error fetching dashboard data:", error);
      }
        },
        async fetchGridData() {
      try {
        const response = await apiClient.get(`/user/grid-data`);
        // Expecting response.data.gridData as a 2D array (weeks x days)
        // and response.data.monthStart as array for month label positions
        this.gridData = response.data.gridData || [];
        this.monthStart = response.data.monthStart || [];
      } catch (error) {
        // If API fails, gridData will remain empty
        console.error("Error fetching grid data:", error);
      }
        },
 
        getIntensityClass(quizAttempted) {
      if (quizAttempted > 3) return 'high';
      if (quizAttempted > 1) return 'medium';
      if (quizAttempted > 0) return 'low';
      return 'none';
        },
        getTooltipText(day) {
      return day.date
        ? `Date: ${day.date}\nQuiz Attempted: ${day.quizAttempted}\nCorrect: ${day.correct}\nIncorrect: ${day.incorrect}\nQuestions: ${day.questions}\nHighest Score: ${day.highestScore}`
        : 'No data';
        },
        levelColor(level) {
      if (level === "Beginner") return "linear-gradient(90deg,#f6d365 0%,#fda085 100%)";
      if (level === "Intermediate") return "linear-gradient(90deg,#a1c4fd 0%,#c2e9fb 100%)";
      if (level === "Advanced") return "linear-gradient(90deg,#667eea 0%,#764ba2 100%)";
      return "#b2bec3";
        }
      }
    };
</script>    

<style scoped>
/* --- ADVANCED PROFILE CARD --- */
.quiz-history-adv{
  display: flex;
  flex-direction: column;
  gap: 12px;
  align-items: flex-start;
  background: linear-gradient(120deg, #f1f2f6 0%, #dff9fb 100%);
  box-shadow: 0 8px 24px rgba(58,123,213,0.10);
  border-radius: 18px;
  padding: 24px 20px;
}
#card{
  border-bottom: 2px solid #3a7bd5;
  box-shadow:2px 2px 10px rgba(58,123,213,0.1);
  margin-bottom: 10px;
}
.profile-card-adv {
  display: flex;
  justify-content: center;
  align-items: stretch;
  gap: 40px;
  background: linear-gradient(120deg, #e0eafc 0%, #cfdef3 100%);
  border-radius: 18px;
  box-shadow: 0 8px 32px rgba(58,123,213,0.10);
  padding: 32px 24px;
  margin-bottom: 30px;
  position: relative;
  flex-wrap: wrap;
}
.profile-pic-adv {
  display: flex;
  flex-direction: column;
  align-items: center;
  border-right: 2px solid #dfe4ea;
  padding-right: 30px;
  min-width: 180px;
  max-width: 220px;
  justify-content: center;
}
.profile-pic-adv img {
  width: 150px;
  height: 150px;
  border-radius: 10%;
  object-fit: cover;
  box-shadow: 0 4px 16px rgba(106,137,204,0.15);
  margin-bottom: 10px;
  border: 4px solid #fff;
}
.profile-pic-adv img:hover {
  transform: scale(1.05);
  transition: transform 0.3s ease;
  box-shadow: 0 6px 20px rgba(106,137,204,0.2);
}
.profile-pic-adv p {
  font-size: 1.2rem;
  font-weight: bold;
  margin: 8px 0 0 0;
  color: #222f3e;
}
.badge-level {
  display: inline-block;
  margin-top: 8px;
  padding: 6px 16px;
  border-radius: 20px;
  color: #fff;
  font-size: 0.95rem;
  font-weight: 600;
  box-shadow: 0 2px 8px rgba(67,198,172,0.12);
}

.profile-details-adv {
  display: flex;
  flex-direction: column;
  justify-content: center;
  border-right: 2px solid #dfe4ea;
  padding: 0 30px;
  min-width: 220px;
  max-width: 350px;
}
.profile-details-adv p {
  margin: 0 0 10px 0;
  font-size: 1.08rem;
  color: #222f3e;
  display: flex;
  align-items: center;
  gap: 8px;
}
.profile-details-adv b {
  color: #3a7bd5;
  font-weight: 600;
}
.profile-details-adv i {
  color: #60a3bc;
}
.profile-stats-adv {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
  align-items: flex-start;
  padding-left: 30px;
  justify-content: flex-start;
}
.stat-card {
  background: #fff;
  border-radius: 14px;
  box-shadow: 0 2px 8px rgba(67,198,172,0.08);
  padding: 16px 18px;
  min-width: 90px;
  min-height: 90px;
  display: flex;
  flex-direction: column;
  align-items: center;
  transition: box-shadow 0.2s;
  border: 1px solid #e1e8ed;
  position: relative;
}
.stat-card:hover {
  box-shadow: 0 4px 16px rgba(58,123,213,0.13);
  z-index: 2;
}
.stat-icon {
  font-size: 2rem;
  margin-bottom: 4px;
}
.stat-label {
  font-size: 0.95rem;
  color: #636e72;
  font-weight: 500;
}
.stat-value {
  font-size: 1.15rem;
  font-weight: bold;
  color: #3a7bd5;
}
.stat-icon.gold { color: #f6b93b; }
.stat-icon.yellow { color: #f9ca24; }
.stat-icon.blue { color: #38ada9; }
.stat-icon.green { color: #00b894; }
.stat-icon.purple { color: #6c5ce7; }
.stat-icon.red { color: #e17055; }

/* --- CONTRIBUTION GRAPH ADVANCED --- */
.contribution-card-adv {
  flex-direction: column;
  gap: 18px;
  align-items: flex-start;
  background: linear-gradient(120deg, #f1f2f6 0%, #dff9fb 100%);
  box-shadow: 0 8px 24px rgba(67,198,172,0.12);
  border-radius: 18px;
  padding: 24px 20px;
}
.contribution-graph-adv {
  display: grid;
  gap: 5px;
  margin-left: 10px;
  justify-content: center;
  align-items: center;
}
.legend-adv {
  display: flex;
  align-items: center;
  gap: 4px;
  margin-top: 10px;
  font-size: 0.95rem;
  color: #636e72;
}
.legend-adv .day {
  margin: 0 2px;
  border: none;
}
.months {
  display: grid;
  grid-template-columns: repeat(53, 1fr);
  justify-content: space-between;
}
.month-label {
  text-align: center;
  font-size: 12px;
  margin-bottom: 5px;
}
.grid {
  display: grid;
  grid-template-columns: repeat(53, 1fr);
  gap: 2px;
}
.week {
  display: flex;
  flex-direction: column;
}
.day {
  width: 12px;
  height: 12px;
  margin: 2px;
  border-radius: 3px;
  cursor: pointer;
  background-color: #ebedf0;
  position: relative;
  border: 1px solid #dfe4ea;
  transition: background 0.2s, border 0.2s;
}
.day.high {
  background-color: #216e39;
  border-color: #216e39;
}
.day.medium {
  background-color: #40c463;
  border-color: #40c463;
}
.day.low {
  background-color: #9be9a8;
  border-color: #9be9a8;
}
.day.none {
  background-color: #ebedf0;
  border-color: #dfe4ea;
}
.day .dot {
  display: block;
  width: 4px;
  height: 4px;
  background: #fff;
  border-radius: 50%;
  position: absolute;
  left: 4px;
  top: 4px;
}
.day:hover {
  border: 2px solid #3a7bd5;
  z-index: 2;
}

/* --- QUIZ HISTORY ADVANCED --- */
.quiz-history-card-adv {
  width: 18rem;
  border-radius: 18px;
  box-shadow: 0 8px 24px rgba(58,123,213,0.10);
  overflow: hidden;
  background: linear-gradient(135deg, #e0eafc 0%, #cfdef3 100%);
  border: 1px solid #e1e8ed;
  transition: transform 0.18s, box-shadow 0.18s;
}
.quiz-history-card-adv:hover {
  transform: translateY(-4px) scale(1.03);
  box-shadow: 0 12px 32px rgba(58,123,213,0.18);
}
.quiz-history-card-adv .card-title {
  font-size: 1.15rem;
  font-weight: bold;
  color: #3a7bd5;
  margin-bottom: 10px;
}
.quiz-history-card-adv .btn-group .btn-info {
  background: linear-gradient(90deg, #3a7bd5 0%, #00b894 100%);
  color: #fff;
  border: none;
  font-weight: 600;
}
.quiz-history-card-adv .btn-group .btn-light {
  background: #fff;
  color: #3a7bd5;
  border: 1px solid #3a7bd5;
  font-weight: 600;
}
.quiz-history-card-adv .btn-group .btn-info:hover,
.quiz-history-card-adv .btn-group .btn-light:hover {
  opacity: 0.85;
}


/* --- RESPONSIVE --- */
@media screen and (max-width: 900px) {
  .profile-card-adv {
    flex-direction: column;
    align-items: stretch;
    gap: 18px;
  }
  .profile-pic-adv,
  .profile-details-adv {
    border-right: none;
    padding-right: 0;
    padding-left: 0;
    min-width: unset;
    max-width: unset;
  }
  .profile-stats-adv {
    padding-left: 0;
    justify-content: flex-start;
  }
}
@media screen and (max-width: 720px) {
  #card {
    flex-wrap: wrap;
    font-size: 14px;
    align-items: center;
  }
  #history {
    max-height: 350px;
    overflow-y: auto;
  }
  .bx {
    overflow-x: auto;
    white-space: nowrap;
    max-width: 100%;
  }
  .contribution-graph-adv {
    display: inline-block;
    min-width: 800px;
  }
  .grid {
    display: flex;
    flex-wrap: nowrap;
  }
  .week {
    display: flex;
    flex-direction: column;
  }
  .quiz-history-card-adv {
    width: 100%;
    min-width: 220px;
    max-width: 100vw;
  }
}
</style>
