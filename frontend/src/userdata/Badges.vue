<template>
  <div id="Badges">
    <h2 class="title">🏆 Achievements & Badges</h2>

    <div class="level-section">
      <div class="level-info">
        <i class="fa-solid fa-star"></i>
        <span class="points">{{ points }} Points</span>
        <span class="level">| {{ currentLevel.name }}</span>
      </div>
      <div class="progress-bar">
        <div
          class="progress"
          :style="{ width: progressPercent + '%' }"
        ></div>
      </div>
      <div class="level-range">
        <span>Level {{ currentLevelIndex + 1 }}</span>
        <span>{{ nextLevel ? 'Next: ' + nextLevel.name : 'Max Level Achieved!' }}</span>
      </div>
      <p class="hint">
        Earn <b>100 points</b> for each correct answer.<br>
        Answer more questions to level up and unlock new badges!
      </p>
    </div>

    <div class="levels-table-section">
      <h3 class="table-title">🎯 Level Progression Table</h3>
      <table class="levels-table">
        <thead>
          <tr>
            <th>Level</th>
            <th>Correct Answers Required</th>
            <th>Badge Name</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="(level, idx) in LEVELS"
            :key="level.name"
            :class="{ active: idx === currentLevelIndex }"
          >
            <td>
              <span v-if="idx === currentLevelIndex" class="current-level-indicator">⭐</span>
              {{ idx + 1 }}
            </td>
            <td>{{ level.min }} - {{ level.max }}</td>
            <td>{{ level.name }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="badges-container">
      <div class="badge" v-for="badge in badges" :key="badge.id">
        <i class="fa-solid fa-trophy"></i>
        <h4 style="color: #1a237e;">{{ badge.name }}</h4>
        <p style="color: #555;">{{ badge.description }}</p>
        <span class="badge-points">🏅 {{ badge.points }} pts</span>
      </div>
    </div>
    <div class="no-badges" v-if="badges.length === 0">
      <p>No badges earned yet. Keep participating in quizzes to earn badges!</p>
    </div>
  </div>
</template>

<script>
import apiClient from '../api';
const LEVELS = [
  { min: 1, max: 10, name: "Level 1" },
  { min: 11, max: 30, name: "Level 2" },
  { min: 31, max: 50, name: "Level 3" },
  { min: 51, max: 70, name: "Level 4" },
  { min: 71, max: 90, name: "Level 5" },
  { min: 91, max: 110, name: "Level 6" },
  { min: 111, max: 130, name: "Solver" },
  { min: 131, max: 300, name: "Pro" },
  { min: 301, max: 500, name: "Expert" },
  { min: 501, max: 1000, name: "Master" },
  { min: 1001, max: 2000, name: "Legend" },
  { min: 2001, max: 5000, name: "Ultra Legend" }
];

export default {
  name: 'Badges',
  data() {
    return {
      badges: [],
      correctAnswers: 0,
      points: 0,
      LEVELS
    };
  },
  computed: {
    currentLevel() {
      const q = this.correctAnswers;
      return (
        LEVELS.find(lvl => q >= lvl.min && q <= lvl.max) ||
        LEVELS[LEVELS.length - 1]
      );
    },
    currentLevelIndex() {
      return LEVELS.findIndex(
        lvl =>
          this.correctAnswers >= lvl.min &&
          this.correctAnswers <= lvl.max
      );
    },
    nextLevel() {
      return LEVELS[this.currentLevelIndex + 1] || null;
    },
    progressPercent() {
      if (!this.nextLevel) return 100;
      const curr = this.currentLevel;
      const range = this.nextLevel.min - curr.min;
      const progress = this.correctAnswers - curr.min + 1;
      return Math.min(100, Math.round((progress / range) * 100));
    }
  },
  created() {
    this.fetchBadges();
    this.fetchStats();
  },
  methods: {
    async fetchBadges() {
      try {
        const response = await apiClient.get('/user/badges');
        this.badges = response.data;
      } catch (error) {
        console.error('Error fetching badges:', error);
      }
    },
    async fetchStats() {
      try {
        const response = await apiClient.get('/user/stats');
        this.correctAnswers = response.data.correctAnswers || 0;
        this.points = this.correctAnswers * 100;
      } catch (error) {
        console.error('Error fetching stats:', error);
      }
    }
  }
};
</script>

<style scoped>
#Badges {

 
  background: linear-gradient(120deg, #f0f7ff 60%, #e0f7fa 100%);
  border-radius: 24px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.12);
  padding: 3rem 2.5rem;
}
.title {
  text-align: center;
  font-size: 2.8rem;
  margin-bottom: 2.5rem;
  color: #1a237e;
  letter-spacing: 2px;
  font-weight: 900;
  text-shadow: 0 2px 8px #b3c6ff;
}
.level-section {
  background: linear-gradient(90deg, #e3f2fd 60%, #fce4ec 100%);
  border-radius: 18px;
  padding: 2rem 2.5rem;
  margin-bottom: 2.5rem;
  box-shadow: 0 4px 16px rgba(76,175,80,0.08);
}
.level-info {
  display: flex;
  align-items: center;
  font-size: 1.7rem;
  gap: 1.2rem;
  margin-bottom: 1rem;
  font-weight: 700;
}
.level-info .fa-star {
  color: #ffd700;
  font-size: 2.2rem;
  filter: drop-shadow(0 2px 4px #fffde7);
}
.points {
  font-weight: bold;
  color: #1565c0;
  font-size: 1.5rem;
}
.level {
  color: #ff4081;
  font-weight: 800;
  font-size: 1.3rem;
}
.progress-bar {
  background: #e0e7ef;
  border-radius: 12px;
  height: 22px;
  margin: 1rem 0;
  overflow: hidden;
  width: 100%;
  box-shadow: 0 2px 8px #b2ebf2;
}
.progress {
  background: linear-gradient(90deg, #4e8cff 60%, #7ed957 100%);
  height: 100%;
  transition: width 0.5s;
  border-radius: 12px 0 0 12px;
}
.level-range {
  display: flex;
  justify-content: space-between;
  font-size: 1.2rem;
  color: #888;
  margin-bottom: 0.7rem;
  font-weight: 600;
}
.hint {
  font-size: 1.1rem;
  color: #333;
  margin-top: 0.7rem;
  background: #fffde7;
  border-radius: 8px;
  padding: 0.7rem 1rem;
  box-shadow: 0 1px 4px #ffe082;
  text-align: center;
}

.levels-table-section {
  margin: 2.5rem 0 2rem 0;
  background: #f3f6fb;
  border-radius: 16px;
  padding: 2rem 2.5rem;
  box-shadow: 0 2px 12px #b2ebf2;
}
.table-title {
  font-size: 1.5rem;
  color: #1976d2;
  margin-bottom: 1.2rem;
  text-align: center;
  font-weight: 700;
  letter-spacing: 1px;
}
.levels-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  font-size: 1.25rem;
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 8px #b2ebf2;
}
.levels-table th, .levels-table td {
  padding: 1.1rem 1.5rem;
  text-align: center;
}
.levels-table th {
  background: #e3f2fd;
  color: #1976d2;
  font-size: 1.2rem;
  font-weight: 800;
  border-bottom: 2px solid #b3e5fc;
}
.levels-table tr.active {
  background: linear-gradient(90deg, #b2ff59 60%, #81d4fa 100%);
  font-weight: 900;
  color: #1a237e;
  font-size: 1.3rem;
  box-shadow: 0 2px 8px #b2ebf2;
}
.levels-table tr:not(.active):hover {
  background: #f1f8e9;
}
.current-level-indicator {
  color: #ffd700;
  font-size: 1.5rem;
  margin-right: 0.5rem;
  vertical-align: middle;
}

.badges-container {
  display: flex;
  flex-wrap: wrap;
  gap: 2rem;
  justify-content: center;
  margin-top: 2.5rem;
}
.badge {
  background: linear-gradient(120deg, #fffde7 60%, #e1bee7 100%);
  border-radius: 16px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.09);
  padding: 2rem 2.5rem;
  min-width: 260px;
  min-height: 220px;
  text-align: center;
  position: relative;
  font-size: 1.25rem;
  transition: transform 0.2s;
}
.badge:hover {
  transform: scale(1.06) rotate(-2deg);
  box-shadow: 0 8px 32px #b2ebf2;
}
.badge .fa-trophy {
  color: #ffb300;
  font-size: 3rem;
  margin-bottom: 0.7rem;
  filter: drop-shadow(0 2px 8px #fffde7);
}
.badge-points {
  display: block;
  margin-top: 0.8rem;
  color: #4e8cff;
  font-weight: 800;
  font-size: 1.2rem;
  letter-spacing: 1px;
}
.no-badges {
  text-align: center;
  color: #888;
  margin-top: 2.5rem;
  font-size: 1.2rem;
}
@media (max-width: 900px) {
  #Badges {
    padding: 1.2rem 0.5rem;
    max-width: 100vw;
  }
  .level-section, .levels-table-section {
    padding: 1rem 0.5rem;
  }
  .badges-container {
    gap: 1rem;
  }
  .badge {
    min-width: 180px;
    padding: 1rem 0.7rem;
  }
}
</style>