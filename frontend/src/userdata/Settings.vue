<template>
  <div id="card" >
    <h4 style="margin-bottom: 20px">Account Ownership and Control</h4>

    <div class="ds" >
      <!-- Two-Step Authentication -->
      <div id="row">
        <div class="ds">
          <label for="two-step-verfication">Two-Step-Authentication</label>
          <div class="checkbox-wrapper-5">
            <div class="check">
              <input v-model="twoStepAuth" id="check-5" type="checkbox" />
              <label for="check-5"></label>
            </div>
          </div>
        </div>
      </div>

      <!-- Visibility -->
      <div id="row">
        <div class="ds">
          <label for="visiblity">Visibility</label>
          <div class="checkbox-wrapper-6">
            <div class="check-6">
              <input v-model="visibility" id="check-6" type="checkbox" />
              <label for="check-6"></label>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="ds">
      <!-- Change Password -->
      <div id="row">
        <div class="ds">
          <label for="change-password">Change Password</label>
          <button type="button" @click="openPasswordModel">Click me</button>
        </div>
      </div>

      <!-- Default Screen Mode -->
      <div id="row">
        <div class="ds">
          <label for="screen-mode">Default Screen Mode</label>
          <div style="display: flex; align-items: center; gap: 10px;">
            <select v-model="mode" id="mode" style="width: 100px;" :disabled="!editScreen">
              <option value="default">Default</option>
              <option value="dark">Dark</option>
              <option value="light">Light</option>
            </select>
            <button v-if="!editScreen" type="button" @click="openEditScreen"><i class="fa-solid fa-edit"></i></button>
            <button v-if="editScreen" type="button" @click="saveScreen"><i class="fa-solid fa-save"></i></button>
          </div>
        </div>
      </div>
    </div>

    <div class="ds">
      <!-- Deactivate Account -->
      <div id="row">
        <div class="ds">
          <label for="deactivate-account">Deactivate Account</label>
          <button type="button" @click="openDeactivateModal">Click me</button>
        </div>
      </div>

      <!-- Delete Account -->
      <div id="row">
        <div class="ds">
          <label for="delete-account">Delete Account</label>
          <button type="button" @click="openDeleteModal">Click me</button>
        </div>
      </div>
    </div>

    <!-- Deactivate Account Modal -->
    <div v-if="showDeactivateModal" class="modal">
      <div class="modal-content">
        <h3>Deactivate Account</h3>
        <p>Please enter your email to deactivate your account:</p>
        <input type="email" v-model="deactivateEmail" placeholder="Enter your email" style="margin-bottom: 10px;" />
        <div class="modal-buttons">
          <button @click="confirmDeactivation">Confirm</button>
          <button @click="closeDeactivateModal">Cancel</button>
        </div>
      </div>
    </div>
   
    <!-- Delete Account Modal -->
    <div v-if="showDeleteModal" class="modal">
      <div class="modal-content">
        <h3>Delete Account</h3>
        <p>Please enter your username and password to delete your account:</p>
        <div class="input-group flex-nowrap">
          <span class="input-group-text" id="addon-wrapping">@</span>
          <input type="text" class="form-control" placeholder="Username" aria-label="Username"
            aria-describedby="addon-wrapping" v-model="deleteUsername">
        </div>
        <input type="password" id="deletepass" v-model="deletePassword" placeholder="Enter your password" />
        <div class="modal-buttons">
          <button @click="confirmDeletion">Confirm</button>
          <button @click="closeDeleteModal">Cancel</button>
        </div>
      </div>
    </div>


    <!-- Change Password-->
    <div v-if="showPasswordModal" class="modal">
      <div class="modal-content">
        <h3>Change Password</h3>
        <p>Please enter your assword :</p>
        <input type="password" v-model="old_pass" placeholder="Enter your old password" required
          style="margin-bottom: 10px;">
        <input type="password" v-model="new_pass" placeholder="Enter your new password" required
          style="margin-bottom: 10px;">
        <input type="password" v-model="confirm_pass" placeholder="Confirm your new password" required
          style="margin-bottom: 10px;">
        <div class="modal-buttons">
          <button @click="confirmPassword">Confirm</button>
          <button @click="closePasswordModal">Cancel</button>
        </div>
      </div>
    </div>
    </div>
 
  <div id="card"  >
    <h4>Reports and Reminders</h4>
    <div class="ds" style="align-items: flex-start;">
      <!-- Daily Reminders -->
      <div id="row" style="display: flex; flex-direction: column; gap: 10px;">
        <div class="ds">
          <label for="email-reports">Daily Reminders</label>
          <input class="switch" type="checkbox" v-model="dailyReminder" />
        </div>
        <div v-if="dailyReminder" style="display: flex;align-items: center;justify-content: center;gap: 10px;">
          <input type="time" v-model="reminderTime" @input="updateDailyReminderMessage" :disabled="!editMode"
            style="padding: 5px; font-size: 14px; border: 1px solid #ddd; border-radius: 5px;" />

          <!-- Buttons -->
          <i v-if="!editMode" class="fa-solid fa-edit" @click="toggleEditMode"
            style="color: blue; cursor: pointer; font-size: 18px;" title="Edit Reminder Time"></i>
          <i v-if="editMode" class="fa-solid fa-save" @click="saveReminderTime"
            style="color: green; cursor: pointer; font-size: 18px;" title="Save Reminder Time"></i>
        </div>
        <p v-if="!editMode && dailyReminder" class="info-message">
          <i class="fa-solid fa-circle-info" style="font-size: 18px;"></i>
          <strong>⏰ Daily Reminder Update: Your daily reminder is set for <span style="color: blue;">{{ reminderTime
          }}</span>. Make sure to stay on top of your tasks every day!</strong>

        </p>


      </div>
      <!-- Monthly Reports -->
      <div id="row" style="display: flex; flex-direction: column; gap: 10px;">
        <div class="ds">
          <label for="sms-reminders">Monthly Activity Reports</label>
          <input class="switch1" type="checkbox" v-model="monthlyReport" />
        </div>
        <p v-if="monthlyReport" class="info-message">
          <i class="fa-solid fa-circle-info" style="font-size: 18px;"></i>
          <strong>📅 Monthly Reports Update: Your monthly report will be delivered straight to your inbox on the 1st day
            of each month. Stay informed and on track!</strong>
        </p>
      </div>
    </div>
  </div>
  <div id="card" style="display: flex; align-items: center; gap: 10px;" v-if="monthlyReport">
    <h4>Monthly Reports Data</h4>
    <input type="month" style="padding: 10px 15px;border-radius: 10px;" @change="updateReport">

  </div>
  <div id="card">
    <h4>Account Reports</h4>

  </div>
</template>

<script>
import apiClient from '../api';
export default {
  name: "Badges",
  data() {
    return {
      showDeactivateModal: false,
      showDeleteModal: false,
      showPasswordModal: false,
      mode: "default",
      twoStepAuth: false,
      visibility: false,

      deactivateEmail: "",
      deleteUsername: "",
      deletePassword: "",
      dailyReminder: false,
      reminderTime: "09:00",
      dailyReminderMessage: "",

      monthlyReport: false,
      editMode: false,
      editScreen: false,

      old_pass: "",
      new_pass: "",
      confirm_pass: "",


    };
  },

  methods: {

    async fetchData() {
      try {
        const response = await apiClient.get(`/user/Dashboard/settings`, { withCredentials: true });
        const data = response.data;
        const privacy = data.privacy || {};
        const user_activity = data.user_activity || {};
        const basic_settings = data.basic_settings || {};
        this.visibility = privacy.profile_visibility === true || privacy.profile_visibility === "1";
        this.twoStepAuth = privacy.two_step_authentication === true || privacy.two_step_authentication === "1" || privacy.two_factor_authentication === "1";
        this.dailyReminder = user_activity.daily_reminder === true || user_activity.daily_reminder === "1";
        this.reminderTime = user_activity.daily_reminder_time || "";
        this.monthlyReport = user_activity.monthly_activity_report === true || user_activity.monthly_activity_report === "1";
        this.updateDailyReminderMessage();
        this.mode = basic_settings.default_screen_mode || "default";
      } catch (error) {
        console.error("Error fetching user settings:", error);
      }
    },
    async saveScreen() {
      try {
        await apiClient.put(`/user/Dashboard/settings`, {
          basic_settings: { default_screen_mode: this.mode }
        }, { withCredentials: true });
        this.editScreen = false;
      } catch (error) {
        alert("Failed to save screen mode.");
      }
    },
    async updateDailyReminderMessage() {
      this.dailyReminderMessage = `Daily reminders set for ${this.reminderTime}.`;
      if (this.dailyReminder) {
        try {
          await apiClient.put(`/user/Dashboard/settings`, {
            user_activity: {
              daily_reminder: this.dailyReminder,
              daily_reminder_time: this.reminderTime
            }
          }, { withCredentials: true });
        } catch (error) {
          alert("Failed to update daily reminder.");
        }
      }
    },
    toggleEditMode() {
      this.editMode = !this.editMode;
    },
    async saveReminderTime() {
      this.editMode = false;
      this.dailyReminderMessage = `Daily reminders saved at ${this.reminderTime}.`;
      try {
        await apiClient.put(`/user/Dashboard/settings`, {
          user_activity: {
            daily_reminder: this.dailyReminder,
            daily_reminder_time: this.reminderTime
          }
        }, { withCredentials: true });
      } catch (error) {
        alert("Failed to save reminder time.");
      }
    },
    async openPasswordModel() {
      this.showPasswordModal = true;
    },
    closePasswordModal() {
      this.showPasswordModal = false;
      this.old_pass = "";
      this.new_pass = "";
      this.confirm_pass = "";
    },
    async confirmPassword() {
      if (!this.old_pass || !this.new_pass || !this.confirm_pass) {
        alert("Please fill all fields.");
        return;
      }
      if (this.new_pass !== this.confirm_pass) {
        alert("New passwords do not match.");
        return;
      }
      try {
        await apiClient.post(`/user/Dashboard/settings`, {
          action: "change_password",
          old_password: this.old_pass,
          new_password: this.new_pass
        }, { withCredentials: true });
        alert("Password changed successfully");
        this.closePasswordModal();
      } catch (error) {
        alert("Failed to change password.");
      }
    },
    openEditScreen() {
      this.editScreen = true;
    },
    openDeactivateModal() {
      this.showDeactivateModal = true;
    },
    closeDeactivateModal() {
      this.showDeactivateModal = false;
      this.deactivateEmail = "";
    },
    async confirmDeactivation() {
      if (!this.deactivateEmail) {
        alert("Please enter your email.");
        return;
      }
      try {
        await apiClient.post(`/user/Dashboard/settings`, {
          action: "deactivate_account",
          email: this.deactivateEmail
        }, { withCredentials: true });
        alert(`Account deactivation email sent to: ${this.deactivateEmail}`);
        this.closeDeactivateModal();
      } catch (error) {
        alert("Failed to deactivate account.");
      }
    },
    openDeleteModal() {
      this.showDeleteModal = true;
    },
    closeDeleteModal() {
      this.showDeleteModal = false;
      this.deleteUsername = "";
      this.deletePassword = "";
    },
    async confirmDeletion() {
      if (!this.deleteUsername || !this.deletePassword) {
        alert("Please enter username and password.");
        return;
      }
      try {
        await apiClient.delete(`/user/Dashboard/settings`, {
          data: {
            action: "delete_account",
            username: this.deleteUsername,
            password: this.deletePassword
          },
          withCredentials: true
        });
        alert(`Account deleted for username: ${this.deleteUsername}`);
        this.closeDeleteModal();
      } catch (error) {
        alert("Failed to delete account.");
      }
    },
    async updateReport(e) {
      const month = e.target.value;
      try {
        await apiClient.post(`/user/Dashboard/settings`, {
          action: "monthly_report",
          month
        }, { withCredentials: true });
        alert("Monthly report requested.");
      } catch (error) {
        alert("Failed to request monthly report.");
      }
    },
  },
  watch: {
    twoStepAuth(val) {
      apiClient.put(`/user/Dashboard/settings`, {
        privacy: { two_step_authentication: val }
      }, { withCredentials: true });
    },
    visibility(val) {
      apiClient.put(`/user/Dashboard/settings`, {
        privacy: { profile_visibility: val }
      }, { withCredentials: true });
    },
    dailyReminder(val) {
      apiClient.put(`/user/Dashboard/settings`, {
        user_activity: { daily_reminder: val, daily_reminder_time: this.reminderTime }
      }, { withCredentials: true });
    },
    monthlyReport(val) {
      apiClient.put(`/user/Dashboard/settings`, {
        user_activity: { monthly_activity_report: val }
      }, { withCredentials: true });
    }
  },
  mounted() {
   
    this.fetchData();
  },
};
</script>

<style scoped>
.info-message {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #f3e5f5;
  border-left: 5px solid blueviolet;
  border-radius: 5px;
  padding: 10px;
  color: blueviolet;
  font-size: 14px;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
  animation: fadeIn 0.5s ease-in-out;
}

.switch1 {
  position: relative;
  height: 1.5rem;
  width: 3rem;
  cursor: pointer;
  appearance: none;
  -webkit-appearance: none;
  border-radius: 9999px;
  background-color: rgba(100, 116, 139, 0.377);
  transition: all .3s ease;
}

.switch1:checked {
  background-color: rgba(236, 72, 153, 1);
}

.switch1::before {
  position: absolute;
  content: "";
  left: calc(1.5rem - 1.6rem);
  top: calc(1.5rem - 1.6rem);
  display: block;
  height: 1.6rem;
  width: 1.6rem;
  cursor: pointer;
  border: 1px solid rgba(100, 116, 139, 0.527);
  border-radius: 9999px;
  background-color: rgba(255, 255, 255, 1);
  box-shadow: 0 3px 10px rgba(100, 116, 139, 0.327);
  transition: all .3s ease;
}

.switch1:hover::before {
  box-shadow: 0 0 0px 8px rgba(0, 0, 0, .15)
}

.switch:checked:hover::before {
  box-shadow: 0 0 0px 8px rgba(236, 72, 153, .15)
}

.switch1:checked:before {
  transform: translateX(100%);
  border-color: rgba(236, 72, 153, 1);
}

.switch {
  position: relative;
  height: 1.5rem;
  width: 3rem;
  cursor: pointer;
  appearance: none;
  -webkit-appearance: none;
  border-radius: 9999px;
  background-color: rgba(100, 116, 139, 0.377);
  transition: all .3s ease;
}

.switch:checked {
  background-color: rgba(236, 72, 153, 1);
}

.switch::before {
  position: absolute;
  content: "";
  left: calc(1.5rem - 1.6rem);
  top: calc(1.5rem - 1.6rem);
  display: block;
  height: 1.6rem;
  width: 1.6rem;
  cursor: pointer;
  border: 1px solid rgba(100, 116, 139, 0.527);
  border-radius: 9999px;
  background-color: rgba(255, 255, 255, 1);
  box-shadow: 0 3px 10px rgba(100, 116, 139, 0.327);
  transition: all .3s ease;
}

.switch:hover::before {
  box-shadow: 0 0 0px 8px rgba(0, 0, 0, .15)
}

.switch:checked:hover::before {
  box-shadow: 0 0 0px 8px rgba(236, 72, 153, .15)
}

.switch:checked:before {
  transform: translateX(100%);
  border-color: rgba(236, 72, 153, 1);
}

.checkbox-wrapper-6 .check-6 {
  --size: 25px;
  position: relative;
  background: linear-gradient(90deg, #a1c4fd, #c2e9fb);
  /* New gradient color */
  line-height: 0;
  perspective: 400px;
  font-size: var(--size);
}

.checkbox-wrapper-6 .check-6 input[type="checkbox"],
.checkbox-wrapper-6 .check-6 label,
.checkbox-wrapper-6 .check-6 label::before,
.checkbox-wrapper-6 .check-6 label::after,
.checkbox-wrapper-6 .check-6 {
  appearance: none;
  display: inline-block;
  border-radius: var(--size);
  border: 0;
  transition: 0.35s ease-in-out;
  box-sizing: border-box;
  cursor: pointer;
}

.checkbox-wrapper-6 .check-6 label {
  width: calc(2.2 * var(--size));
  height: var(--size);
  background: #d3d3d3;
  /* Default background */
  overflow: hidden;
}

.checkbox-wrapper-6 .check-6 input[type="checkbox"] {
  position: absolute;
  z-index: 1;
  width: calc(0.8 * var(--size));
  height: calc(0.8 * var(--size));
  top: calc(0.1 * var(--size));
  left: calc(0.1 * var(--size));
  background: linear-gradient(45deg, #e0e0e0, #f5f5f5);
  box-shadow: 0 6px 7px rgba(0, 0, 0, 0.3);
  outline: none;
  margin: 0;
}

.checkbox-wrapper-6 .check-6 input[type="checkbox"]:checked {
  left: calc(1.3 * var(--size));
}

.checkbox-wrapper-6 .check-6 input[type="checkbox"]:checked+label {
  background: transparent;
}

.checkbox-wrapper-6 .check-6 label::before,
.checkbox-wrapper-6 .check-6 label::after {
  content: "· ·";
  position: absolute;
  overflow: hidden;
  left: calc(0.15 * var(--size));
  top: calc(0.5 * var(--size));
  height: var(--size);
  letter-spacing: calc(-0.04 * var(--size));
  color: #9b9b9b;
  font-family: "Times New Roman", serif;
  z-index: 2;
  font-size: calc(0.6 * var(--size));
  border-radius: 0;
  transform-origin: 0 0 calc(-0.5 * var(--size));
  backface-visibility: hidden;
}

.checkbox-wrapper-6 .check-6 label::after {
  content: "●";
  top: calc(0.65 * var(--size));
  left: calc(0.2 * var(--size));
  height: calc(0.1 * var(--size));
  width: calc(0.35 * var(--size));
  font-size: calc(0.2 * var(--size));
  transform-origin: 0 0 calc(-0.4 * var(--size));
}

.checkbox-wrapper-6 .check-6 input[type="checkbox"]:checked+label::before,
.checkbox-wrapper-6 .check-6 input[type="checkbox"]:checked+label::after {
  left: calc(1.55 * var(--size));
  top: calc(0.4 * var(--size));
  line-height: calc(0.1 * var(--size));
  transform: rotateY(360deg);
}

.checkbox-wrapper-6 .check-6 input[type="checkbox"]:checked+label::after {
  height: calc(0.16 * var(--size));
  top: calc(0.55 * var(--size));
  left: calc(1.6 * var(--size));
  font-size: calc(0.6 * var(--size));
  line-height: 0;
}

button {
  padding: 10px;
  background-color: #007bff;
  color: white;
  border: none;
  border-radius: 40px;
  cursor: pointer;
}

button:hover {
  background-color: #4caf50;
}

/* Modal Styles */
.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
}

.modal-content {
  background: white;
  padding: 20px;
  border-radius: 10px;
  width: 400px;
  text-align: center;
}

.modal input {
  padding: 10px;
  width: 100%;
  border: 1px solid #ccc;
  border-radius: 5px;
}

#deletepass {
  margin-top: 10px;
  margin-bottom: 10px;
}

.modal-buttons {
  display: flex;
  justify-content: space-between;
  gap: 10px;
}

.modal-buttons button {
  width: 45%;
}

button {
  padding: 10px;
  background-color: #007bff;
  color: white;
  border: none;
  border-radius: 40px;
  cursor: pointer;
}

button:hover {
  background-color: #4CAF50;
}
h4{
  padding: 10px;
  border-bottom: 1px solid #154cb4;
  display: inline-block;
  border-radius: 15px;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
}
.ds{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 30px;
  margin-bottom: 5px;
  padding: 5px;
  width: 100%;
 
  border-left: 3px solid #0ee243;
  border-radius: 15px;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
}
@media screen and (max-width: 600px) {
  .ds {
    flex-wrap: wrap;
  }
  
}
label {
  font-size: 16px;
  color: #333;
  font-weight: bold;
}

#row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  

}

input[type="text"],
input[type="date"],
select {
  width: 100%;
  padding: 10px;
  font-size: 14px;
  border: 1px solid #ccc;
  border-radius: 5px;
  box-sizing: border-box;
  transition: border-color 0.3s ease-in-out;
}

input[type="text"]:focus,
input[type="date"]:focus,
select:focus {
  border-color: #007bff;
  outline: none;
}

select {
  background-color: #fff;
  appearance: none;
  cursor: pointer;
}

option {
  font-size: 14px;
}

#mode option:first-child {
  background-color: #aaa;
  color: #fff;
}

#mode option:nth-child(2) {
  background-color: #0e0d0d;
  color: #fff;
}

.checkbox-wrapper-5 .check {
  --size: 25px;
  position: relative;
  background: linear-gradient(90deg, #f19af3, #f099b5);
  line-height: 0;
  perspective: 400px;
  font-size: var(--size);
}

.checkbox-wrapper-5 .check input[type="checkbox"],
.checkbox-wrapper-5 .check label,
.checkbox-wrapper-5 .check label::before,
.checkbox-wrapper-5 .check label::after,
.checkbox-wrapper-5 .check {
  appearance: none;
  display: inline-block;
  border-radius: var(--size);
  border: 0;
  transition: .35s ease-in-out;
  box-sizing: border-box;
  cursor: pointer;
}

.checkbox-wrapper-5 .check label {
  width: calc(2.2 * var(--size));
  height: var(--size);
  background: #d7d7d7;
  overflow: hidden;
}

.checkbox-wrapper-5 .check input[type="checkbox"] {
  position: absolute;
  z-index: 1;
  width: calc(.8 * var(--size));
  height: calc(.8 * var(--size));
  top: calc(.1 * var(--size));
  left: calc(.1 * var(--size));
  background: linear-gradient(45deg, #dedede, #ffffff);
  box-shadow: 0 6px 7px rgba(0, 0, 0, 0.3);
  outline: none;
  margin: 0;
}

.checkbox-wrapper-5 .check input[type="checkbox"]:checked {
  left: calc(1.3 * var(--size));
}

.checkbox-wrapper-5 .check input[type="checkbox"]:checked+label {
  background: transparent;
}

.checkbox-wrapper-5 .check label::before,
.checkbox-wrapper-5 .check label::after {
  content: "· ·";
  position: absolute;
  overflow: hidden;
  left: calc(.15 * var(--size));
  top: calc(.5 * var(--size));
  height: var(--size);
  letter-spacing: calc(-0.04 * var(--size));
  color: #9b9b9b;
  font-family: "Times New Roman", serif;
  z-index: 2;
  font-size: calc(.6 * var(--size));
  border-radius: 0;
  transform-origin: 0 0 calc(-0.5 * var(--size));
  backface-visibility: hidden;
}

.checkbox-wrapper-5 .check label::after {
  content: "●";
  top: calc(.65 * var(--size));
  left: calc(.2 * var(--size));
  height: calc(.1 * var(--size));
  width: calc(.35 * var(--size));
  font-size: calc(.2 * var(--size));
  transform-origin: 0 0 calc(-0.4 * var(--size));
}

.checkbox-wrapper-5 .check input[type="checkbox"]:checked+label::before,
.checkbox-wrapper-5 .check input[type="checkbox"]:checked+label::after {
  left: calc(1.55 * var(--size));
  top: calc(.4 * var(--size));
  line-height: calc(.1 * var(--size));
  transform: rotateY(360deg);
}

.checkbox-wrapper-5 .check input[type="checkbox"]:checked+label::after {
  height: calc(.16 * var(--size));
  top: calc(.55 * var(--size));
  left: calc(1.6 * var(--size));
  font-size: calc(.6 * var(--size));
  line-height: 0;
}

.cards {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  padding: 20px;
  min-width: 100px;
  max-width: 150px;
  min-height: 100px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}

.cards p {
  margin: 0;
  font-size: 1.2em;
}

.cards i {
  font-size: 4em;
  color: #4CAF50;
  margin-bottom: 1px;
}



#card {
  padding: 20px;
  background: #f1f2f6;
  border-radius: 15px;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}


#card p {
  font-size: 1rem;
  color: #101010;
  margin: 10px;
}
</style>