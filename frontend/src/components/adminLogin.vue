<template>
  <div id="login">
    <!-- Header -->
    <header class="header glass">
      <div id="logo">
        <img :src="logo" alt="IQArena Logo" />
        <h1>IQArena</h1>
      </div>
      <nav id="links" :class="{ 'mobile-menu': isMobileMenuOpen }">
        <router-link to="/"><span class="material-symbols-outlined">home</span>Home</router-link>
        <router-link to="/about"><span class="material-symbols-outlined">info</span>About</router-link>
        <router-link to="/privacy"><span class="material-symbols-outlined">security</span>Privacy</router-link>
        <router-link to="/commonIssues"><span class="material-symbols-outlined">connect_without_contact</span>Contact Us</router-link>
      </nav>
      <button class="menu-toggle" @click="toggleMobileMenu">
        <span class="material-symbols-outlined">menu</span>
      </button>
    </header>

    <!-- Main Auth Card -->
    <main class="auth-main">
      <section class="auth-card glass">
        <form class="auth-form" @submit.prevent="login">
          <h2>Developer Login</h2>
          <p class="subtitle">Sign in as Admin</p>
          <div class="input-group">
            <input v-model="loginForm.username" type="text" required placeholder="Username" />
            <span class="material-symbols-outlined">person</span>
          </div>
          <div class="input-group">
            <input v-model="loginForm.password" type="password" required placeholder="Password" />
            <span class="material-symbols-outlined">lock</span>
          </div>
          <button class="primary-btn">Sign In</button>
        </form>
        <div class="dev-link">
          <span>Sign in as User?</span>
          <button class="ghost" @click="$router.push('/login')">User Login</button>
        </div>
      </section>
    </main>

    <!-- Notification Toast -->
    <transition name="slide-fade">
      <div v-if="notification.show" class="toasti" :class="notification.type">
        {{ notification.message }}
        <span class="close-icon" @click="notification.show = false">✖</span>
      </div>
    </transition>

    <footer class="glass">&copy;2025 IQArena. All rights reserved!</footer>
  </div>
</template>

<script>
import apiClient from '../api';
export default {
  name: 'AdminLogin',
  data() {
    return {
      loginForm: {
        username: '',
        password: ''
      },
      notification: {
        show: false,
        message: '',
        type: ''
      },
      isMobileMenuOpen: false,
      logo: require('@/assets/logo.png'),
    }
  },
  methods: {
    toggleMobileMenu() {
      this.isMobileMenuOpen = !this.isMobileMenuOpen;
    },
    async login() {
      try {
        const response = await apiClient.post('/admin/login', this.loginForm, {
          headers: { "Content-Type": "application/json" },
          withCredentials: true
        });
        if (response.data.success) {
          this.notification = {
            show: true,
            message: 'Login successful!',
            type: 'success'
          };
          localStorage.removeItem('token');
          localStorage.setItem('token', response.data.admin_token);
          this.$router.push(`/admin-panel/Dashboard`);
        } else {
          this.notification = {
            show: true,
            message: response.data.message,
            type: 'error'
          };
        }
      } catch (error) {
        this.notification = {
          show: true,
          message: error.response?.data?.message || 'Login failed. Please try again.',
          type: 'error'
        };
      }
    }
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Moo+Lah+Lah&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');

#login {
  min-height: 100vh;
  background: linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%);
  font-family: 'Roboto', sans-serif;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.glass {
  background: rgba(255,255,255,0.25);
  box-shadow: 0 8px 32px 0 rgba(31,38,135,0.18);
  backdrop-filter: blur(8px);
  border-radius: 18px;
  border: 1px solid rgba(255,255,255,0.18);
}

.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 18px 32px;
  margin: 24px auto 0 auto;
  width: 90%;
  max-width: 1100px;
  background: rgba(255,255,255,0.18);
  border-radius: 18px;
}

#logo {
  display: flex;
  align-items: center;
  gap: 12px;
}

#logo img {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  border: 2px solid #fff;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}

#logo h1 {
  font-family: "Moo Lah Lah", serif;
  color: #7f00ff;
  font-size: 2.2rem;
  letter-spacing: 2px;
  margin: 0;
}

#links {
  display: flex;
  gap: 18px;
}

#links a {
  display: flex;
  align-items: center;
  gap: 6px;
  text-decoration: none;
  font-size: 1.1rem;
  padding: 8px 18px;
  color: #7f00ff;
  border-radius: 8px;
  font-weight: 500;
  transition: background 0.2s, color 0.2s;
}

#links a:hover {
  background: #fbc2eb;
  color: #fff;
}

.menu-toggle {
  display: none;
  background: none;
  border: none;
  cursor: pointer;
  font-size: 2rem;
  color: #7f00ff;
}

.auth-main {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 32px 0;
}

.auth-card {
  width: 410px;
  max-width: 95vw;
  padding: 38px 36px 24px 36px;
  display: flex;
  flex-direction: column;
  align-items: stretch;
  position: relative;
  margin-bottom: 44px;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 12px;
  animation: fadeIn 0.5s;
}

.auth-form h2 {
  margin: 0 0 2px 0;
  font-size: 2rem;
  color: #7f00ff;
  font-weight: 700;
}

.subtitle {
  color: #888;
  font-size: 1rem;
  margin-bottom: 8px;
}

.input-group {
  display: flex;
  align-items: center;
  background: rgba(255,255,255,0.7);
  border-radius: 8px;
  padding: 0 12px;
  border: 1px solid #e0e0e0;
  transition: border 0.2s;
}

.input-group:focus-within {
  border: 1.5px solid #7f00ff;
}

.input-group input {
  border: none;
  outline: none;
  background: transparent;
  padding: 14px 0;
  font-size: 1rem;
  flex: 1;
}

.input-group .material-symbols-outlined {
  color: #b39ddb;
  font-size: 1.3rem;
  margin-left: 8px;
}

.primary-btn {
  background: linear-gradient(90deg, #7f00ff 0%, #e100ff 100%);
  color: #fff;
  border: none;
  border-radius: 8px;
  padding: 12px 0;
  font-size: 1.1rem;
  font-weight: 700;
  cursor: pointer;
  margin-top: 8px;
  transition: background 0.2s;
}
.primary-btn:hover {
  background: linear-gradient(90deg, #e100ff 0%, #7f00ff 100%);
}

.dev-link {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-top: 18px;
  font-size: 1rem;
}
.dev-link .ghost {
  background: none;
  border: 1.5px solid #7f00ff;
  color: #7f00ff;
  border-radius: 8px;
  padding: 6px 18px;
  font-weight: 700;
  cursor: pointer;
  transition: background 0.2s, color 0.2s;
}
.dev-link .ghost:hover {
  background: #7f00ff;
  color: #fff;
}

footer {
  margin: 32px auto 18px auto;
  text-align: center;
  color: #7f00ff;
  font-size: 1.1rem;
  padding: 12px 0;
  width: 90%;
  max-width: 1100px;
  background: rgba(255,255,255,0.18);
  border-radius: 18px;
}

.toasti {
  position: fixed;
  bottom: 40px;
  right: 40px;
  padding: 18px 28px;
  background: #7f00ff;
  border-radius: 12px;
  font-size: 1.1rem;
  color: #fff;
  font-weight: 600;
  box-shadow: 0 4px 16px rgba(0,0,0,0.18);
  z-index: 2000;
  display: flex;
  align-items: center;
  gap: 18px;
  animation: slideIn 0.5s forwards;
}
.toasti.success { background: #28a745; }
.toasti.error { background: #dc3545; }
.toasti.info { background: #17a2b8; }
.toasti.warning { background: #ffc107; color: #333; }
.close-icon {
  cursor: pointer;
  font-size: 1.2rem;
  margin-left: 8px;
}

@media (max-width: 900px) {
  .header, footer { max-width: 98vw; }
  .auth-card { padding: 28px 8vw 18px 8vw; }
}
@media (max-width: 600px) {
  .header, footer { padding: 10px 4vw; }
  .auth-card { padding: 18px 2vw 12px 2vw; }
  .auth-main { margin: 12px 0; }
}
@media (max-width: 768px) {
  #links {
    display: none;
    flex-direction: column;
    position: absolute;
    top: 70px;
    right: 10px;
    background: rgba(255,255,255,0.95);
    padding: 10px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
  }
  #links.mobile-menu {
    display: flex;
    width: 180px;
  }
  .menu-toggle {
    display: block;
  }
}
@media (max-width: 480px) {
  #logo h1 { font-size: 1.3rem; }
  .header { flex-direction: row; padding: 8px 2vw; }
  .auth-card { padding: 10px 2vw 8px 2vw; }
  footer { font-size: 0.95rem; }
}

/* Animations */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(24px);}
  to { opacity: 1; transform: none;}
}
.fade-enter-active, .fade-leave-active { transition: opacity 0.4s; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
.slide-fade-enter-active { transition: all 0.5s; }
.slide-fade-enter-from { opacity: 0; transform: translateX(80px);}
@keyframes slideIn {
  from { transform: translateX(120%);}
  to { transform: translateX(0);}
}
</style>
