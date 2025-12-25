<template>
  <div class="contact">
    <header>
      <span class="back-icon" @click="goBack">
        <span class="material-symbols-outlined">arrow_back</span>
      </span>
      <h2>Contact Form</h2>
    </header>

    <div class="container-md">
      <form @submit.prevent="submitForm" ref="contactForm" class="needs-validation" novalidate>
        <div class="row g-2">
          <div class="col-md">
            <div class="form-floating">
              <input type="email" class="form-control" id="floatingInputGrid" placeholder="name@example.com" v-model="form.email" required>
              <label for="floatingInputGrid">Email address</label>
              <div class="invalid-feedback">
                Please provide a valid email.
              </div>
            </div>
          </div>
          <div class="col-md">
            <div class="form-floating">
              <select class="form-select" id="floatingSelectGrid" v-model="form.option" required>
                <option value="" disabled selected>Issues</option>
                <option value="login">Login Issue</option>
                <option value="registration">Registration Issue</option>
                <option value="accounts">Account Issue</option>
                <option value="other">Other</option>
                <option value="forgot-password">Forgot-Password</option>
              </select>
              <label for="floatingSelectGrid">Select Issues</label>
              <div class="invalid-feedback">
                Please select an option.
              </div>
            </div>
          </div>
        </div>
        <div class="form-floating">
          <textarea class="form-control" placeholder="Leave a comment here" id="floatingTextarea2"
            style="height: 100px" v-model="form.comments" required></textarea>
          <label for="floatingTextarea2">Comments</label>
          <div class="invalid-feedback">
            Please enter your comments.
          </div>
        </div>
        <div style="display: flex;align-items: center;justify-content: center;gap: 20px;" >
          <button class="btn btn-primary mt-3" type="submit" :disabled="submitting">
            {{ submitting ? "Submitting..." : "Submit" }}
          </button>
          <button class="btn btn-danger mt-3" type="button" @click="resetForm">Reset</button>
        </div>
      </form>
    </div>
    <div v-if="notification.show" class="toasti" :class="notification.type">
      {{ notification.message }}
      <span class="close-icon" @click="notification.show = false">✖</span>
    </div>
    <footer>&copy;2025 IQArena. All rights reserved!</footer>
  </div>
</template>

<script>
import apiClient from '../api';

export default {
  name: "Contact",
  data() {
    return {
      form: {
        email: "",
        option: "",
        comments: "",
      },
      notification: {
        show: false,
        type: "",
        message: "",
      },
   
      submitting: false,
    };
  },

  methods: {
    goBack() {
      window.history.back();
    },



    async submitForm() {
      if (!this.validateForm()) {
        return;
      }
      this.submitting = true;
      try {
        const response = await apiClient.post(`/user/commonIssues`, this.form, {
         
          withCredentials: true,
        });

        this.notification = {
          show: true,
          type: "success",
          message: response.data.message,
        };
        this.resetForm();
      } catch (error) {
        this.notification = {
          show: true,
          type: "error",
          message: "Error submitting issue. Please try again.",
        };
      } finally {
        this.submitting = false;
      }
    },

    resetForm() {
      this.form = { email: "", option: "", comments: "" };
      this.$refs.contactForm.classList.remove("was-validated");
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
