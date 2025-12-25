<template>
  <div id="cnt">
    <div :class="['main-content', { collapsed: isCollapsed }]">
      <div id="logo">
        <img :src="logo" alt="Logo" />
        <h1>IQArena</h1>
      </div>
      <hr>
      <div id="btns">
        <router-link class="btn" to="/admin-panel/Dashboard">
          <i class="fa-brands fa-dashcube"></i>
          <span class="btn-txt">Dashboard</span>
        </router-link>
        <router-link class="btn" to="/admin-panel/Dashboard/QuizAnalytics">
          <i class="fa-brands fa-quinscape"></i>
          <span class="btn-txt">Quiz Analytics</span>
        </router-link>
        <router-link class="btn" to="/admin-panel/Dashboard/UserAnalytics">
          <i class="fa-solid fa-ranking-star"></i>
          <span class="btn-txt">User Analytics</span>
        </router-link>
        <router-link class="btn" to="/admin-panel/Dashboard/Overview">
          <i class="fa-solid fa-chart-simple"></i>
          <span class="btn-txt">Overview</span>
        </router-link>
        <router-link class="btn" to="/admin-panel/Dashboard/Earning">
          <i class="fa-solid fa-money-bills"></i>
          <span class="btn-txt">Earning</span>
        </router-link>
      </div>
      <hr>
      <div id="profile">
        <h5>Account Pages</h5>
        <router-link class="btn" to="/admin-panel/Dashboard/generateQuiz">
          <i class="fa-solid fa-pen"></i>
          <span class="btn-txt">Generate Quiz</span>
        </router-link>
        <router-link class="btn" to="/admin-panel/Dashboard/helpsol">
          <i class="fa-solid fa-question-circle"></i>
          <span class="btn-txt">Help Solution</span>
        </router-link>
        <div id="dark" class="btn" @click="addDesktop">
          <i class="fa-solid fa-add"></i> <span>Desktop</span>
        </div>
      </div>
    </div>
    <div class="second-main-content">
      <div class="top">
        <div style="display: flex; align-items: center;gap: 30px;">
          <button class="btn btn-primary" @click="toggleSidebar"><i class="fa-solid fa-bars"></i></button>
          <h5 class="hello" style="display:flex;align-items: flex-end;">
            <span>
              <img src="https://media.giphy.com/media/hvRJCLFzcasrR4ia7z/giphy.gif" alt="" style="width: 30px;height: 30px;">
            </span> Admin !!
          </h5>
        </div>
        <div id="search" @keydown.enter="search">
          <input
            type="search"
            name="search"
            id="ser-input"
            placeholder="Search user, quiz, subject, chapter..."
            v-model="searchText"
            @input="onSearchInput"
            autocomplete="off"
          />
          <i class="fa-solid fa-search" @click="search"></i>
          <i class="fa-solid fa-microphone mic" :class="{ 'fa-beat': isListening }" @click="toggleMicrophone"></i>
          <div v-if="showResults && searchResults.length" class="search-results">
            <div
              v-for="result in searchResults"
              :key="result.type + '-' + result.id"
              class="search-result-item"
              @click="goToResult(result)"
            >
              <span class="result-type">{{ result.type }}</span>
              <span class="result-title">{{ result.title }}</span>
            </div>
          </div>
          <div v-if="showResults && !searchResults.length && searchText" class="search-results">
            <div class="search-result-item">No results found.</div>
          </div>
        </div>
        <div class="dropdown">
          <button type="button" class="btn btn-primary">
            <i class="fa-solid fa-file-bell" style="margin-right: 10px;"></i><b class="noti">Notifications</b>
            <span class="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger">
              {{ notifications.length }}
              <span class="visually-hidden">unread messages</span>
            </span>
          </button>
          <div class="dropdown-content">
                  <div v-for="(notification, idx) in notifications.slice(0, 6)" :key="notification.id">
              <p>
                {{ notification.message }}
                <span style="color: #d4acfb; position: relative;float: right;" @click="markAsRead(notification.id)">
                  <i class="fas fa-check-double"></i>
                </span>

              </p>
              <hr v-if="idx < notifications.length - 1" />
            </div>
          </div>
        </div>
        <div class="dropdown">
          <button class="dropbtn btn btn-primary" @click="logout()"><i class="fas fa-right-from-bracket"
              style="margin-right: 10px;"></i><b class="log">Logout</b></button>
        </div>
      </div>
      <div class="mid">
        <router-view />
      </div>
    </div>

  </div>
</template>

<script>
import logo from "@/assets/logo.png";
import { Chart, registerables } from "chart.js/auto";
import apiClient from "../api";
Chart.register(...registerables);
import notification_sound from '@/assets/new-notification-09-352705.mp3';

export default {
  name: "Admin",
  data() {
    return {
      isCollapsed: false,
      logo: logo,
      searchText: "",
      isListening: false,
      recognition: null,
      isDarkMode: false,
      notification: {
        show: false,
        message: '',
        type: ''
      },
      notifications: [],
      previousNotificationCount: 0,
      searchResults: [],
      showResults: false,
      searchTimeout: null,
      deferredPrompt: null,
    };
  },
    watch: {
    notifications(newVal) {
      if (newVal.length > this.previousNotificationCount) {
        this.playNotificationSound();
      }

      // Always update previous count
      this.previousNotificationCount = newVal.length;
    }
  },
  methods: {
      playNotificationSound() {
      const audio = new Audio(notification_sound);
      audio.volume = 0.5; // Set volume
      audio.play();
    },
    addDesktop() {
      if (window.matchMedia('(display-mode: standalone)').matches) {
        alert("App is already installed on your desktop.");
        return;
      }
      if (this.deferredPrompt) {
        this.deferredPrompt.prompt();
        this.deferredPrompt.userChoice.then((choiceResult) => {
          if (choiceResult.outcome === 'accepted') {
            alert('App will be added to your desktop!');
          } else {
            alert('Add to desktop was dismissed.');
          }
          this.deferredPrompt = null;
        });
      } else {
        alert("To add this app to your desktop, use your browser's 'Add to Home screen' or 'Install App' option.");
      }
    },
    async logout() {
      try {
        await apiClient.post("/admin/logout", {}, { withCredentials: true });
        this.$router.push('/');
      } catch (error) {
        console.error("Logout Error:", error);
   
      }
    },

    toggleSidebar() {
      this.isCollapsed = !this.isCollapsed;
    },
    toggleMicrophone() {
      if (!this.recognition) {
        this.initSpeechRecognition();
      }
      if (this.isListening) {
        this.recognition.stop();
      } else {
        this.recognition.start();
      }
      this.isListening = !this.isListening;
    },
    initSpeechRecognition() {
      const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!SpeechRecognition) {
        alert("Speech recognition is not supported in this browser.");
        return;
      }
      this.recognition = new SpeechRecognition();
      this.recognition.lang = "en-US";
      this.recognition.interimResults = false;
      this.recognition.addEventListener("result", (event) => {
        const transcript = event.results[0][0].transcript;
        this.searchText = transcript;
        this.onSearchInput();
      });
      this.recognition.addEventListener("error", (event) => {
        console.error("Speech recognition error:", event);
        this.isListening = false;
      });
      this.recognition.addEventListener("end", () => {
        this.isListening = false;
      });
    },
    onSearchInput() {
      clearTimeout(this.searchTimeout);
      if (!this.searchText.trim()) {
        this.searchResults = [];
        this.showResults = false;
        return;
      }
      this.searchTimeout = setTimeout(this.search, 400);
    },
    async search() {
      if (!this.searchText.trim()) {
        this.searchResults = [];
        this.showResults = false;
        return;
      }
      try {
        // Example API endpoint: /admin/search?q=searchText
        const res = await apiClient.get('/admin/search', {
          params: { q: this.searchText.trim() },
          withCredentials: true
        });
        // Expected response: { users: [], quizzes: [], subjects: [], chapters: [] }
        const { users = [], quizzes = [], subjects = [], chapters = [] } = res.data;
        this.searchResults = [
          ...users.map(u => ({ type: 'User', id: u.id, title: u.name || u.username })),
          ...quizzes.map(q => ({ type: 'Quiz', id: q.id, title: q.title })),
          ...subjects.map(s => ({ type: 'Subject', id: s.id, title: s.name })),
          ...chapters.map(c => ({ type: 'Chapter', id: c.id, title: c.name }))
        ];
        this.showResults = true;
      } catch (err) {
        this.searchResults = [];
        this.showResults = true;
      }
    },
        markAsRead(notificationId) {
      // Remove the notification from the list
      const response = apiClient.post('/admin/notification/read', { id: notificationId }, {
        withCredentials: true
      });
      this.fetchNotifications();
    },
    fetchNotifications() {
      apiClient.get('/admin/notifications', { withCredentials: true })
        .then(response => {
          this.notifications = response.data;
        })
        .catch(error => {
          console.error("Error fetching notifications:", error);
        });
    },
    goToResult(result) {
      this.showResults = false;
      this.searchText = "";
      // Redirect based on type
      if (result.type === 'User') {
        this.$router.push(`/admin-panel/Dashboard/UserAnalytics/${result.id}`, { params: { userId: result.id } });
      } else if (result.type === 'Quiz') {
        this.$router.push(`/admin-panel/Dashboard/QuizAnalytics/${result.id}`, { params: { quizId: result.id } });
      } else if (result.type === 'Subject') {
        this.$router.push(`/admin-panel/Dashboard/Subject/${result.id}`, { params: { subjectId: result.id } });
      } else if (result.type === 'Chapter') {
        this.$router.push(`/admin-panel/Dashboard/Chapter/${result.id}`, { params: { chapterId: result.id } });
      }
    },
    handleClickOutside(e) {
      const searchBox = this.$el.querySelector('#search');
      if (searchBox && !searchBox.contains(e.target)) {
        this.showResults = false;
      }
    }
  },
  mounted() {
    window.addEventListener('beforeinstallprompt', (e) => {
      e.preventDefault();
      this.deferredPrompt = e;
    });
        this.fetchNotifications();
    setInterval(() => {
      this.fetchNotifications();
    }, 100000); 
    // Hide search results on click outside
    document.addEventListener('click', this.handleClickOutside);
  },
  beforeUnmount() {
    document.removeEventListener('click', this.handleClickOutside);
  }
};
</script>

<style scoped>



.mid {
  overflow-y: auto;

  max-height: 84vh;
}

.mid::-webkit-scrollbar {
  display: none;
  /* Hides scrollbar for WebKit browsers */
}

#search {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #f4f4f4;
  padding: 10px;
  border-radius: 10px;
  width: 100%;
  margin: 10px 0;
  position: relative;

}

#search input {
  border: none;
  background: none;
  outline: none;
  width: 100%;
  font-size: 1rem;
  padding: 10px;
}

#cnt {
  display: flex;
  width: 100vw;
  height: 100vh;
}
.dropdown-content i:hover {
  color: #3dff07;
}
.second-main-content {
 
  flex: 1;
  transition: margin-left 0.3s ease-in-out, width 0.3s ease-in-out;
  padding: 20px;
  padding-top: 10px;
  background: linear-gradient(to bottom, #edd9f3, #ede3ef);
  height: 100vh;
  overflow-y: auto;
  margin-left: 250px;
  /* Default when sidebar is open */
  width: calc(100vw - 250px);
  /* Remaining space */
}

.main-content {
  position: fixed;
  left: 0;
  top: 0;
  height: 100vh;
  width: 250px;
  /* Default expanded width */
  background:linear-gradient(to bottom, #db8eef, #efa9f5);
  color: white;
  transition: width 0.3s ease-in-out;
  overflow-x: hidden;
  display: flex;
  flex-direction: column;
  padding: 10px;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
}


/* When Sidebar is Collapsed */
.main-content.collapsed {
  width: 80px;
}

.main-content.collapsed+.second-main-content {
  margin-left: 80px;
  width: calc(100vw - 80px);
}



/* Collapsed state */
.main-content.collapsed {
  width: 80px;
  display: flex;
  flex-direction: column;
  align-items: center;
  background: #fff;
  /* Only icons visible */
}



.main-content.collapsed #logo h1 {
  display: none;
}




.main-content.collapsed .btn {
  justify-content: center;
}

.main-content.collapsed .btn i {
  margin-right: 0;
}

.main-content.collapsed .btn span,
.main-content.collapsed h5 {
  display: none;
}


.main-content.collapsed #btns,
.main-content.collapsed #profile {
  margin: 15px;
  padding: 5px;
}

.main-content.collapsed #btns .btn,
.main-content.collapsed #profile .btn {
  padding: 10px;
  width: 40px;
  border-radius: 50%;
  margin: 5px;
}

.main-content.collapsed .btn-txt {
  display: none;

}

@import url("@/assets/styles.css");


.dark-mode {
  background-color: #121212;
  color: #ffffff;
}



.switch {
  font-size: 10px;
  position: relative;
  display: inline-block;
  width: 3.5em;
  height: 2em;
}

.fa-solid {
  cursor: pointer;
  ;
}

/* Hide default HTML checkbox */
.switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

/* The slider */
.slider {
  position: absolute;
  cursor: pointer;
  inset: 0;
  background: #d4acfb;
  border-radius: 50px;
  transition: all 0.4s cubic-bezier(0.23, 1, 0.320, 1);
}

.slider:before {
  position: absolute;
  content: "";
  height: 1.4em;
  width: 1.4em;
  left: 0.3em;
  bottom: 0.3em;
  background-color: white;
  border-radius: 50px;
  box-shadow: 0 0px 20px rgba(0, 0, 0, 0.4);
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.switch input:checked+.slider {
  background: #b84fce;
}

.switch input:focus+.slider {
  box-shadow: 0 0 1px #b84fce;
}

.switch input:checked+.slider:before {
  transform: translateX(1.6em);
  width: 2em;
  height: 2em;
  bottom: 0;
}



.btn-primary{
  background-color: #e765dc;
  border: none;
  color: #fff;
  transition: background-color 0.3s ease;
}
.btn-primary:hover {
  background-color: #b84fce;
  transform: translateY(-2px);
}

#btns,
#profile {
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 15px;
  width: 100%;
  margin-left: 50px;
}

#btns .btn,
#profile .btn {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 15px;
  font-size: 1rem;
  font-weight: 500;
  color: #fff;
  text-decoration: none;
  border-radius: 10px;
  background: linear-gradient(to right, #b84fce, #c144d7);
  transition: transform 0.3s ease, background 0.3s ease;
}

#btns .btn:hover,
#profile .btn:hover {
  background: #e1acf5;
  transform: translateX(5px);
}


#profile h5 {
  margin-bottom: 15px;
  font-size: 1rem;
  font-weight: 500;
}

#dark {
  display: flex;
  align-items: center;
  gap: 10px;

}





hr {
  width: 80%;
  border: .5px solid #db09bb;
  box-shadow: 0 0 10px rgba(218, 23, 221, 0.1);
  margin: 10px auto;

}

.top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  border-bottom: 1px solid black;
}

#search {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 10px 15px;
  background: #f1f2f6;
  border-radius: 30px;
  width: 40%;
  border: 1px solid #262627;
  box-shadow: 0px 5px 10px rgba(0, 0, 0, 0.1);

}

#search input {
  flex: 1;
  padding: 5px;
  outline: none;
  border: none;
  background: transparent;
  font-size: 1rem;
}

#search:hover {
  border: 1px solid green;
}



.dropdown-content {
  display: none;
  /* Hidden by default */
  position: absolute;
  top: 100%;
  /* Position below the button */
  left: 0;
  background-color: #fde7ff;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.2);
  border-radius: 10px;
  padding: 10px;
  z-index: 10;
  min-width: 300px;
}

.dropdown-content p {
  margin: 0;
  padding: 10px;
  font-size: 0.9rem;
  color: #333;
  cursor: pointer;
  border-bottom: 1px solid #f1f1f1;
}

.dropdown-content p:last-child {
  border-bottom: none;
}

.dropdown-content p:hover {
  background-color: #f8f9fa;
  border-radius: 5px;
}






.dropdown:hover .dropdown-content {
  display: block;
}

@media screen and (max-width: 768px) {
  .main-content {
    display: none;
  }

  .second-main-content {
    margin-left: 0;
    width: 100vw;
  }

  .noti,
  .log {
    display: none;
  }

  .hello {
    display: none;
  }

  * {
    font-size: 14px;
  }

  .btn,
  btn-primary {
    padding: 2px;
    background: none;
    color: #030303;
    border: none;

  }

  .btn i,
  .btn-primary i {
    font-size: 16px;
    font-weight: bold;
  }

  .btn:hover {
    all: unset;

  }

  .top {
    justify-content: center;
    gap: 12px;
  }

  #search {
    width: 100%;
  }

  .dropdown-content {
    display: none;
    /* Hidden by default */
    position: absolute;
    top: 100%;
    /* Position below the button */
    right: 0;
    left: -237px;
    margin: 0 auto;
    background-color: #ffffff;

    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.2);
    border-radius: 10px;
    padding: 5px;
    z-index: 10;
    min-width: 300px;
    height: 200px;
    overflow-y: auto;
  }

}
.search-results {
  position: absolute;
  top: 110%;
  left: 0;
  width: 100%;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 4px 10px rgba(0,0,0,0.1);
  z-index: 100;
  max-height: 250px;
  overflow-y: auto;
}
.search-result-item {
  padding: 10px 15px;
  cursor: pointer;
  display: flex;
  gap: 10px;
  align-items: center;
  border-bottom: 1px solid #f1f1f1;
  font-size: 0.98rem;
}
.search-result-item:last-child {
  border-bottom: none;
}
.search-result-item:hover {
  background: #f4f4f4;
}
.result-type {
  font-weight: bold;
  color: #6c5ce7;
  min-width: 70px;
}
.result-title {
  color: #222;
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
/* ...rest of your styles... */
</style>
