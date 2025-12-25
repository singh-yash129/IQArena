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
        <router-link to="/user/commonIssues"><span class="material-symbols-outlined">connect_without_contact</span>Contact Us</router-link>
      </nav>
      <button class="menu-toggle" @click="toggleMobileMenu">
        <span class="material-symbols-outlined">menu</span>
      </button>
    </header>

    <!-- Main Auth Card -->
    <main class="auth-main">
      <section class="auth-card glass">
        <div class="auth-tabs">
          <button :class="{active: !isRightPanelActive}" @click="setPanel(false)">Sign In</button>
          <button :class="{active: isRightPanelActive}" @click="setPanel(true)">Sign Up</button>
          
        </div>
        <transition name="fade" mode="out-in">
          <form v-if="!isRightPanelActive" key="signin" class="auth-form" @submit.prevent="login">
            <h2>Welcome Back</h2>
            <p class="subtitle">Sign in to your account</p>
            <div class="input-group">
              <input v-model="loginForm.email" type="email" required placeholder="Email" />
              <span class="material-symbols-outlined">mail</span>
            </div>
            <div class="input-group">
              <input v-model="loginForm.password" type="password" required placeholder="Password" />
              <span class="material-symbols-outlined">lock</span>
            </div>
            <router-link class="forgot-link" to="/user/forgotPassword">Forgot your password?</router-link>
            <button class="primary-btn">Sign In</button>
            <div class="divider"><span>or</span></div>
            <div class="social-row">
              <i class="fab fa-facebook-f"></i>
              <i class="fab fa-google-plus-g"></i>
              <i class="fab fa-linkedin-in"></i>
              <i class="fab fa-github"></i>
            </div>
          </form>
          <form v-else key="signup" class="auth-form" @submit.prevent="register">
            <h2>Create Account</h2>
            <p class="subtitle">Join IQArena today</p>
            <div class="input-group">
              <input v-model="registerForm.username" type="text" required placeholder="Username" />
              <span class="material-symbols-outlined">person</span>
            </div>
            <div class="input-group">
              <input v-model="registerForm.email" type="email" required placeholder="Email" />
              <span class="material-symbols-outlined">mail</span>
            </div>
            <div class="input-group">
              <input v-model="registerForm.password" type="password" required placeholder="Password" @change="getPasswordStrength()" />
              <span class="material-symbols-outlined">lock</span>
            </div>
            <div class="input-group">
              <input v-model="registerForm.confirmPassword" type="password" required placeholder="Confirm Password" @change="checkPasswords()" />
              <span class="material-symbols-outlined">lock</span>
            </div>
            <div class="password-strength" v-if="registerForm.password">
              <span :class="getPasswordStrength(registerForm.password)">
                {{ getPasswordStrength(registerForm.password) }} Password
              </span>
            </div>
            <div class="terms">
              <input type="checkbox" checked disabled /> You agree to <a href="">Terms and Conditions</a>
            </div>
            <button class="primary-btn">Register</button>
            <div class="divider"><span>or</span></div>
            <div class="social-row">
              <i class="fab fa-facebook-f"></i>
              <i class="fab fa-google-plus-g"></i>
              <i class="fab fa-linkedin-in"></i>
              <i class="fab fa-github"></i>
            </div>
          </form>
        </transition>
        <div class="dev-link">
          <span>Are you a Developer?</span>
          <button class="ghost" @click="$router.push('/admin/login')">Developer Login</button>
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

    <!-- OTP Modal -->
    <transition name="fade">
      <div v-if="otpSent" class="otp-verification glass">
        <h3>Enter OTP</h3>
        <div class="otp-inputs">
          <input v-for="(digit, index) in otpDigits" :key="index" class="otp-input" type="text" maxlength="1"
            @input="focusNext($event, index)" ref="otpInput" v-model="otpDigits[index]" />
        </div>
        <div class="otp-actions">
          <button @click="verifyOtp">Verify OTP</button>
          <button class="ghost" @click="resendOtp">Resend OTP</button>
        </div>
      </div>
    </transition>

    <footer class="glass">&copy;2025 IQArena. All rights reserved!</footer>
  </div>
</template>

<script>
import apiClient from '../api';
export default {
  name: 'Login',
  data() {
    return {
      registerForm: {
        username: '',
        email: '',
        password: '',
        confirmPassword: ''
      },
      loginForm: {
        email: '',
        password: ''
      },
      notification: {
        show: false,
        message: '',
        type: ''
      },
      formReset: false,
      isMobileMenuOpen: false,
      logo: require('@/assets/logo.png'),
      isRightPanelActive: false,
      otpSent: false,
      otpDigits: ['', '', '', '', '', '']
    }
  },
  methods: {
    setPanel(val) {
      this.isRightPanelActive = val;
    },
    async register() {
      try {
        const response = await apiClient.post(
          `/user/register`,
          {
            action: "register",
            username: this.registerForm.username,
            email: this.registerForm.email,
            password: this.registerForm.password,
          },
        );
        if (response.data.success) {
          this.otpSent = true;
          this.showNotification("OTP sent to your email.", "success");
        } else {
          this.showNotification(response.data.message || "Registration failed", "error");
        }
      } catch (error) {
        this.showNotification(error.response?.data?.message || "Registration failed", "error");
      }
    },
    async verifyOtp() {
      try {
        const otpCode = this.otpDigits.join('');
        const response = await apiClient.post(
          `/user/register`, {
          action: "verify-otp",
          email: this.registerForm.email,
          otp: otpCode
        });
        if (response.data.success) {
          
          this.showNotification("User registered successfully!", "success");
          this.otpSent = false;
          this.formReset = true;
          this.registerForm = {
            username: '',
            email: '',
            password: '',
            confirmPassword: ''
          };
          this.otpDigits = ['', '', '', '', '', ''];
          this.$nextTick(() => {
            this.formReset = false;
          });
        } else {
          this.showNotification(response.data.message || "OTP verification failed", "error");
        }
      } catch (error) {
        this.showNotification(error.response?.data?.message || "OTP verification failed", "error");
      }
    },
    async resendOtp() {
      try {
        const response = await apiClient.post(
          `/user/register`,
          {
            action: "resend-otp",
            email: this.registerForm.email
          },
        );
        if (response.data.success) {
          this.showNotification("OTP resent successfully!", "success");
        } else {
          this.showNotification(response.data.message || "Failed to resend OTP", "error");
        }
      } catch (error) {
        this.showNotification(error.response?.data?.message || "Failed to resend OTP", "error");
      }
    },
    focusNext(event, index) {
      if (event.target.value.length === 1 && index < this.otpDigits.length - 1) {
        this.$refs.otpInput[index + 1]?.focus();
      }
    },
    toggleMobileMenu() {
      this.isMobileMenuOpen = !this.isMobileMenuOpen
    },
    checkPasswords() {
      if (this.formReset) return;
      const password = this.registerForm.password;
      const confirmPassword = this.registerForm.confirmPassword;
      if (password !== confirmPassword) {
        this.notification = {
          show: true,
          message: 'Passwords do not match.',
          type: 'error'
        };
        return;
      }
      const strength = this.getPasswordStrength(password);
      if (strength === 'Weak') {
        this.notification = {
          show: true,
          message: 'Password is too weak. Use a mix of uppercase, lowercase, numbers, and symbols.',
          type: 'error'
        };
      } else {
        this.notification.show = false;
      }
    },
    getPasswordStrength(password) {
      let strength = 0;
      if (password.length >= 8) strength++;
      if (/[A-Z]/.test(password)) strength++;
      if (/[a-z]/.test(password)) strength++;
      if (/[0-9]/.test(password)) strength++;
      if (/[^A-Za-z0-9]/.test(password)) strength++;
      if (strength <= 2) return 'Weak';
      if (strength === 3) return 'Medium';
      return 'Strong';
    },
    async login() {
      try {
        const response = await apiClient.post(`/user/login`, this.loginForm);
        if (response.data.success) {
          this.notification = {
            show: true,
            message: 'Login successful!',
            type: 'success'
          };
          localStorage.setItem('token', response.data.access_token);
          this.$router.push(`/user/${response.data.user}/Dashboard`);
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
          message: 'Login failed. Please try again.',
          type: 'error'
        };
      }
    },
    showNotification(message, type) {
      this.notification = { show: true, message, type };
      setTimeout(() => { this.notification.show = false; }, 3000);
    }
  },
  watch: {
  
    'registerForm.password': 'checkPasswords',
    'registerForm.confirmPassword': 'checkPasswords'
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Moo+Lah+Lah&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css');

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

.auth-tabs {
  display: flex;
  justify-content: center;
  gap: 16px;
  margin-bottom: 24px;
}

.auth-tabs button {
  background: none;
  border: none;
  font-size: 1.1rem;
  font-weight: 700;
  color: #7f00ff;
  padding: 8px 24px;
  border-radius: 8px 8px 0 0;
  cursor: pointer;
  transition: background 0.2s, color 0.2s;
}

.auth-tabs button.active,
.auth-tabs button:hover {
  background: #fbc2eb;
  color: #fff;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 9px;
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

.password-strength {
  font-size: 0.95rem;
  margin-top: -10px;
  margin-bottom: 6px;
}
.password-strength .Weak { color: #dc3545; }
.password-strength .Medium { color: #ffc107; }
.password-strength .Strong { color: #28a745; }

.terms {
  font-size: 0.95rem;
  color: #888;
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 4px;
}
.terms a { color: #7f00ff; text-decoration: underline; }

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

.divider {
  display: flex;
  align-items: center;
  text-align: center;
  color: #232121;
  margin: 12px 0 0 0;
  font-size: 0.95rem;
}
.divider span {
 
  padding: 0 12px;
  z-index: 1;
}
.divider:before,
.divider:after {
  content: "";
  flex: 1;
  border-bottom: 1px solid #eee;
  margin: 0 8px;
}

.social-row {
  display: flex;
  justify-content: center;
  gap: 16px;
  margin-top: 2px;
}
.social-row i {
  font-size: 1.3rem;
  color: #7f00ff;
  background: #fff;
  border-radius: 50%;
  padding: 8px;
  border: 1.5px solid #e0e0e0;
  cursor: pointer;
  transition: background 0.2s, color 0.2s;
}
.social-row i:hover {
  background: #7f00ff;
  color: #fff;
}

.forgot-link {
  align-self: flex-end;
  font-size: 0.95rem;
  color: #7f00ff;
  text-decoration: underline;
  margin-bottom: 0;
  margin-top: -8px;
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

.otp-verification {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(255,255,255,0.95);
  padding: 32px 24px;
  border-radius: 18px;
  box-shadow: 0 4px 24px rgba(0,0,0,0.12);
  position: fixed;
  top: 50%;
  left: 50%;
  min-width: 320px;
  transform: translate(-50%, -50%);
  z-index: 3000;
}
.otp-verification h3 {
  margin-bottom: 18px;
  color: #7f00ff;
}
.otp-inputs {
  display: flex;
  gap: 10px;
  margin-bottom: 18px;
}
.otp-input {
  width: 44px;
  height: 44px;
  text-align: center;
  font-size: 1.3rem;
  border: 1.5px solid #7f00ff;
  border-radius: 8px;
  outline: none;
  transition: border-color 0.3s;
  background: #fff;
}
.otp-input:focus {
  border-color: #e100ff;
}
.otp-actions {
  display: flex;
  gap: 12px;
}
.otp-actions button {
  padding: 8px 22px;
  border-radius: 8px;
  border: none;
  background: linear-gradient(90deg, #7f00ff 0%, #e100ff 100%);
  color: #fff;
  font-weight: 700;
  cursor: pointer;
  transition: background 0.2s;
}
.otp-actions .ghost {
  background: none;
  border: 1.5px solid #7f00ff;
  color: #7f00ff;
}
.otp-actions .ghost:hover {
  background: #7f00ff;
  color: #fff;
}

@media (max-width: 900px) {
  .header, footer { max-width: 98vw; }
  .auth-card { padding: 28px 8vw 18px 8vw; }
}
@media (max-width: 600px) {
  .header, footer { padding: 10px 4vw; }
  .auth-card { padding: 18px 2vw 12px 2vw; }
  .auth-main { margin: 12px 0; }
  .otp-verification { min-width: 90vw; }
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
  .otp-verification { min-width: 98vw; }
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
