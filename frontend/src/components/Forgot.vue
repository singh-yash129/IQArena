<template>
  <div class="contact">
    <header>
      <span class="back-icon" @click="goBack">
        <span class="material-symbols-outlined">arrow_back</span>
      </span>
      <h2>Forgot Password</h2>
    </header>

    <!-- Forgot Password Form -->
    <div class="container-md">
      <form @submit.prevent="submitForm" ref="contactForm" class="needs-validation" novalidate>
        <div class="row g-2">
          <div class="col-md">
            <div class="form-floating">
              <input type="email" class="form-control" id="floatingInputGrid" placeholder="name@example.com"
                v-model="forgot.email" required>
              <label for="floatingInputGrid">Email address</label>
              <div class="invalid-feedback">
                Please provide a valid email.
              </div>
            </div>
          </div>
        </div>

        <div style="display: flex; align-items: center; justify-content: center; gap: 20px;">
          <button class="btn btn-primary mt-3" type="submit" :disabled="submitting">
            {{ submitting ? "Submitting..." : "Submit" }}
          </button>
          <button class="btn btn-danger mt-3" type="button" @click="resetForm('email')">Reset</button>
        </div>
      </form>
    </div>

    <div v-if="notification.show" class="toasti" :class="notification.type">
      {{ notification.message }}
      <span class="close-icon" @click="notification.show = false">✖</span>
    </div>

    <!-- OTP Verification Section -->
    <div v-if="otpSent" class="otp-verification">
      <h3>Enter OTP</h3>
      <div class="otp-inputs">
        <input v-for="(digit, index) in otpDigits" :key="index" class="otp-input" type="text" maxlength="1"
          @input="focusNext($event, index)" ref="otpInput" v-model="otpDigits[index]" />
      </div>
      <div style="display: flex; align-items: center; gap: 10px;">
        <button @click="verifyOtp">Verify OTP</button>
        <button @click="resendOtp">Resend OTP</button>
      </div>
    </div>

    <!-- New Password Setup -->
    <div v-if="passwordReset" class="otp-verification">
      <h3>Enter New Password</h3>

      <div class="form-floating">
        <input type="password" class="form-control" id="floatingPassword" placeholder="Password" v-model="forgot.Password">
        <label for="floatingPassword">Password</label>
      </div>

      <div class="form-floating">
        <input type="password" class="form-control" id="floatingPassword" placeholder="Password" v-model="forgot.confrimPassword" @change="setupPassword()">
        <label for="floatingPassword">Confirm Password</label>
        <div class="invalid-feedback">
          Password does not match.
        </div>
      </div>

      <div style="display: flex; align-items: center; gap: 10px;">
        <button class="btn btn-primary" @click="setupPassword">Setup</button>
        <button class="btn btn-danger" @click="resetForm('password')">Reset</button>
      </div>
    </div>

    <footer>&copy;2025 IQArena. All rights reserved!</footer>
  </div>
</template>

<script>
import apiClient from '../api';
import { ref } from 'vue';

export default {
  name: "Forgot",
  data() {
    return {
      forgot: {
        email: "",
        Password: "",
        confrimPassword: "",
      },
      otpSent: false,
      passwordReset: false,
      otpDigits: Array(6).fill(""), // Assuming OTP is 6 digits
      notification: {
        show: false,
        type: "",
        message: "",
      },
  
      submitting: false,
    };
  },

  methods: {
    focusNext(event, index) {
      if (event.target.value.length === 1 && index < this.otpDigits.length - 1) {
        this.$refs.otpInput[index + 1]?.focus();
      }
    },

    goBack() {
      window.history.back();
    },


    async submitForm() {
      if (!this.validateForm()) {
        return;
      }

      this.submitting = true;
      try {
        const apiUrl = process.env.VUE_APP_API_URL || "http://127.0.0.1:5000";
        const response = await apiClient.post(
          `/user/forgotPassword`, 
          { action: 'forgot-password', email: this.forgot.email },
          {
            
            withCredentials: true,
          }
        );

        if (response.data.success) {
          this.otpSent = true;
          this.showNotification("OTP sent to your email.", "success");
        } else {
          this.showNotification(response.data.message || "Failed to send OTP", "error");
        }
      } catch (error) {
        console.error("Submission Error:", error.response?.data || error);
        this.showNotification(error.response?.data?.message || "Error submitting the form.", "error");
      } finally {
        this.submitting = false;
      }
    },

    async verifyOtp() {
      const otpCode = this.otpDigits.join('');
      try {
        const response = await apiClient.post(
          `/user/forgotPassword`, 
          { action: 'verify-otp', email: this.forgot.email, otp: otpCode },
          {
         
            withCredentials: true,
          }
        );

        if (response.data.success) {
          this.passwordReset = true;
          this.otpSent=false;
          this.showNotification("OTP verified, proceed to set your new password.", "success");
        } else {
          this.showNotification(response.data.message || "OTP verification failed.", "error");
        }
      } catch (error) {
        this.showNotification(error.response?.data?.message || "OTP verification failed.", "error");
      }
    },

    async resendOtp() {
      try {
        
        const response = await apiClient.post(
          `/user/forgotPassword`, 
          { action: 'resend-otp', email: this.forgot.email },
          {
           
            withCredentials: true,
          }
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

    async setupPassword() {
      if (this.forgot.Password !== this.forgot.confrimPassword) {
        this.showNotification("Passwords do not match!", "error");
        return;
      }

      try {
        const response = await apiClient.post(
          `/user/forgotPassword`, 
          { action: 'reset-password', email: this.forgot.email, password: this.forgot.Password },
          {
            
            withCredentials: true,
          }
        );

        if (response.data.success) {
          this.passwordReset=false;
          this.showNotification("Password reset successfully!", "success");
        } else {
          this.showNotification(response.data.message || "Password reset failed.", "error");
        }
      } catch (error) {
        this.showNotification(error.response?.data?.message || "Password reset failed.", "error");
      }
    },

    showNotification(message, type) {
      this.notification = { show: true, message, type };
    },

    resetForm(step) {
      if (step === 'email') {
        this.forgot.email = "";
      } else if (step === 'password') {
        this.forgot.Password = "";
        this.forgot.confrimPassword = "";
      }
      this.$refs.contactForm.classList.remove("was-validated"); // Reset validation styling
    },

    validateForm() {
      const form = this.$refs.contactForm;
      form.classList.add("was-validated");
      return form.checkValidity();
    },
  },
};
</script>



<style scoped>
.otp-verification {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: rgba(255, 255, 255, 0.9);
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  position: fixed;
  top: 50%;
  color: rgb(171, 105, 228);
  left: 50%;
  transform: translate(-50%, -50%);
  z-index: 1000;
}

.otp-verification h3 {
  margin-bottom: 20px;
}

.otp-inputs {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

.otp-input {
  width: 40px;
  height: 40px;
  text-align: center;
  font-size: 18px;
  border: 1px solid #d5a1e1;
  border-radius: 5px;
  outline: none;
  transition: border-color 0.3s;
}

.otp-input:focus {
  border-color: #007bff;
}

.otp-verification button {
  margin: 5px;
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  background-color: #da4ced;
  color: #fff;
  cursor: pointer;
  transition: background-color 0.3s;
}

.otp-verification button:hover {
  background-color: #b3008f;
}



.contact {
  font-family: 'Roboto', sans-serif;
  padding: 20px;
  background: #f6f4fa; /* light lavender */
  min-height: 100vh;
  color: #4b2676; /* dark purple */
  border-radius: 10px;
  box-shadow: 0 4px 24px rgba(160, 132, 232, 0.08);
  position: relative;
}

header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 2px solid #d1c4e9; /* light purple border */
  padding-bottom: 10px;
  position: relative;
  z-index: 2;
  background: transparent;
}

.back-icon {
  cursor: pointer;
  font-size: 24px;
  color: #a084e8; /* main purple */
  position: absolute;
  top: 10px;
  left: 10px;
  z-index: 6000;
}

h2 {
  flex-grow: 1;
  margin: 0;
  font-size: 2em;
  text-align: center;
  color: #a084e8; /* main purple */
  position: relative;
  z-index: 2;
  letter-spacing: 1px;
}

.container-md {
  max-width: 720px;
  margin: 123px auto 10px auto;
  position: relative;
  z-index: 2;
  padding: 32px 24px;
  border: 1px solid #d1c4e9; /* light purple border */
  
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 2px 12px rgba(160, 132, 232, 0.06);
}

.form-floating {
  margin-bottom: 1.2rem;
  color: #4b2676; /* dark purple */
}

.form-control,
.form-select {
  background: #e4d8f9; /* light purple */
  border: 1px solid #d1c4e9; /* light purple border */
  color: #4b2676; /* dark purple */
  border-radius: 8px;
  transition: border-color 0.2s;
}

.form-control:focus,
.form-select:focus {
  border-color: #a084e8; /* main purple */
  box-shadow: 0 0 0 2px #a084e833;
}

label {
  color: #7c5fa3; /* lighter purple */
}

.invalid-feedback {
  color: #ff6b6b; /* error red */
}

.btn-primary {
  background: #a084e8; /* main purple */
  border: none;
  color: #fff;
  font-weight: 500;
  border-radius: 8px;
  transition: background 0.2s;
}

.btn-primary:disabled,
.btn-primary:hover {
  background: #bca7e7;
}

.btn-danger {
  background: #ff6b6b; /* error red */
  border: none;
  color: #fff;
  font-weight: 500;
  border-radius: 8px;
  transition: background 0.2s;
}

.btn-danger:hover {
  background: #ff8787;
}

.toasti {
  position: fixed;
  bottom: 20px;
  right: 20px;
  padding: 15px 20px;
  border-radius: 10px;
  font-size: 16px;
  color: #fff;
  font-weight: 500;
  box-shadow: 0 4px 16px rgba(160, 132, 232, 0.18);
  z-index: 1000;
  opacity: 0;
  transform: translateX(100%);
  animation: slideIn 0.5s forwards, fadeOut 3s 2.5s forwards;
}

.toasti.success {
  background-color: #7ed957; /* green */
  border-left: 5px solid #4caf50;
}

.toasti.error {
  background-color: #ff6b6b; /* error red */
  border-left: 5px solid #b21f2d;
}

.close-icon {
  cursor: pointer;
  margin-left: 15px;
  font-weight: bold;
  font-size: 18px;
  transition: transform 0.2s;
}

.close-icon:hover {
  transform: scale(1.2);
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(100%);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes fadeOut {
  to {
    opacity: 0;
    transform: translateX(100%);
  }
}

footer {
  text-align: center;
  padding: 1rem;
  font-size: 0.95rem;
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #9660af;
  color: #fff;
  letter-spacing: 0.5px;
  z-index: 10;
  border-top-left-radius: 12px;
  border-top-right-radius: 12px;
}

@media screen and (max-width: 768px) {
  h2 {
    font-size: 1.5em;
  }
  .back-icon {
    font-size: 20px;
  }
  .container-md {
    padding: 18px 8px;
  }
}

@media screen and (max-width: 480px) {
  h2 {
    font-size: 1.2em;
  }
  .back-icon {
    font-size: 16px;
  }
  .form-floating {
    margin-bottom: 0.5rem;
  }
  .container-md {
    padding: 10px 2px;
  }
}
</style>

