<template>
  <div>
    <div style="display: flex; align-items: center; justify-content: space-between;">
      <div id="data" style="display: flex; align-items: center; gap: 10px;">
        <p style="border-color: #F5C70C;">Quizes: {{ quizzes.length }}</p>
        <p style="border-color: green;">Attempted: {{ attemptedCount }}</p>
        <p style="border-color: red;">Up-Coming: {{ pendingCount }}</p>
      </div>

      <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 5px;">
        <div class="btn-group">
          <button class="btn btn-outline-secondary btn-sm dropdown-toggle" type="button"
            data-bs-toggle="dropdown" aria-expanded="false" style="display: flex; align-items: center;">
            <i class="fa-solid fa-filter" style="margin-right: 4px;"></i>Filter
          </button>
          <ul class="dropdown-menu">
            <li>
              <div class="form-check px-5">
                <input class="form-check-input" type="checkbox" id="filterAttempted" v-model="filters.attempted">
                <label class="form-check-label" for="filterAttempted">Attempted</label>
              </div>
            </li>
            <li>
              <div class="form-check px-5">
                <input class="form-check-input" type="checkbox" id="filterUnderProcess" v-model="filters.upcoming">
                <label class="form-check-label" for="filterUnderProcess">Upcoming</label>
              </div>
            </li>
            <li>
              <div class="form-check px-5">
                <input class="form-check-input" type="checkbox" id="filterCompleted" v-model="filters.active">
                <label class="form-check-label" for="filterCompleted">Active</label>
              </div>
            </li>
            <li>
              <div class="form-check px-5">
                <input class="form-check-input" type="checkbox" id="filterPremium" v-model="filters.premium">
                <label class="form-check-label" for="filterPremium">Premium</label>
              </div>
            </li>
            <li>
              <div class="form-check px-5">
                <input class="form-check-input" type="checkbox" id="filterFree" v-model="filters.free">
                <label class="form-check-label" for="filterFree">Free</label>
              </div>
            </li>
            <li>
              <div class="form-check px-5">
                <input class="form-check-input" type="checkbox" id="filterNotAttempted" v-model="filters.notAttempted">
                <label class="form-check-label" for="filterNotAttempted">Not Attempted</label>
              </div>
            </li>
            <li>
              <div class="d-flex justify-content-between px-4 py-2">
                <button class="btn btn-sm btn-success" @click="applyFilters">Apply</button>
                <button class="btn btn-sm btn-danger" @click="resetFilters">Cancel</button>
              </div>
            </li>
          </ul>
        </div>

        <div class="btn-group">
          <button class="btn btn-outline-secondary btn-sm dropdown-toggle" type="button"
            data-bs-toggle="dropdown" aria-expanded="false" style="display: flex; align-items: center;">
            <i class="fa-solid fa-sort" style="margin-right: 4px;"></i>Sort
          </button>
          <ul class="dropdown-menu">
            <li><a class="dropdown-item" href="#" @click.prevent="setSort('date')"><i class="fa-regular fa-calendar" style="margin-right: 6px;"></i>By Date</a></li>
            <li><a class="dropdown-item" href="#" @click.prevent="setSort('name-asc')"><i class="fa-solid fa-arrow-down-a-z" style="margin-right: 6px;"></i>By Name</a></li>
            <li><a class="dropdown-item" href="#" @click.prevent="setSort('name-desc')"><i class="fa-solid fa-arrow-up-z-a" style="margin-right: 6px;"></i>By Name</a></li>
            <li><a class="dropdown-item" href="#" @click.prevent="setSort('status')"><i class="fa-regular fa-circle-check" style="margin-right: 6px;"></i>By Status</a></li>
          </ul>
        </div>
      </div>
    </div>

    <hr>

    <div class="quizCollection">
      <div
        class="card"
        v-for="quiz in filteredQuizzes"
        :key="quiz.id"
        :style="{ width: '20rem', cursor: quiz.status !== 'Inactive' ? 'pointer' : 'not-allowed', opacity: quiz.status === 'Inactive' ? 0.5 : 1 }"
        @click="handleQuizClick(quiz)"
      >
        <div class="lock-overlay" v-if="isLocked(quiz)">
          <i class="fa-solid fa-lock fa-2x text-warning"></i>
        </div>
        <img
          :src="quiz ? getSubjectImage(quiz.subject.image) : ''"
          class="card-img-top"
          alt="Quiz Image"
          style="height: 200px; object-fit: cover;"
        />
        <div class="card-body" v-if="quiz">
          <p class="card-text">
            <strong class="card-title">{{ quiz.title }}</strong><br />
            <strong>Subject:</strong> {{ quiz.subject.name }}<br />
            <strong>Chapter:</strong> {{ quiz.chapter.name }}<br />
            <strong>Status: </strong>
            <span :class="{
              'text-success': quiz.status === 'attempted',
              'text-danger': quiz.status === 'pending',
              'text-secondary': quiz.status === 'completed'
            }"> {{ quiz.status || quiz.premium }}</span><br />
            <strong>Duration:</strong> {{ quiz.timing }} minutes
          </p>
        </div>
      </div>
      <div v-if="filteredQuizzes.length === 0" class="text-center" style="width: 100%;">
        <p>No quizzes available.</p>
      </div>
    </div>

    <!-- Payment Pop-out Modal -->
    <div class="paymentPage" v-if="showPaymentPage">
      <div class="paymentContent shadow-lg rounded p-4 text-center" style="background: linear-gradient(135deg, #fffbe6 0%, #ffe7ba 100%); border: 2px solid #f5c70c; position: relative;">
        <div v-if="!showProcessing">
          <div class="mb-3">
            <i class="fa-solid fa-crown fa-3x text-warning"></i>
          </div>
          <h2 class="mb-2" style="color: #b8860b;">Premium Quiz</h2>
          <p class="mb-4" style="font-size: 1.1rem; color: #555;">
            <strong>This quiz is premium content.</strong><br>
            Please make a payment to access it.
          </p>
          <p class="mb-4" style="font-size: 1.1rem; color: #555; text-align: left;">
            <strong>Price:</strong> Rs {{ selectedQuizForPayment ? selectedQuizForPayment.price : '500' }}<br>
            <strong>Quiz Title:</strong> {{ selectedQuizForPayment ? selectedQuizForPayment.title : '' }}<br>
            <strong>Subject:</strong> {{ selectedQuizForPayment ? selectedQuizForPayment.subject.name : '' }}<br>
            <strong>Chapter:</strong> {{ selectedQuizForPayment ? selectedQuizForPayment.chapter.name : '' }}<br>
            <strong>Duration:</strong> {{ selectedQuizForPayment ? selectedQuizForPayment.timing : '' }} minutes
          </p>
          <div v-if="!showPaymentOptions" class="d-flex justify-content-center gap-3">
            <button class="btn btn-warning px-4" @click="showPaymentOptions = true">
              <i class="fa-solid fa-credit-card me-2"></i>Proceed to Payment
            </button>
            <button class="btn btn-outline-secondary px-4" @click="closePaymentPage">
              <i class="fa-solid fa-times me-2"></i>Cancel
            </button>
          </div>
          <div v-else>
            <h5 class="mb-3">Select Payment Method</h5>
            <div class="mb-3 text-start">
              <div class="form-check">
                <input class="form-check-input" type="radio" id="upi" value="UPI" v-model="selectedPaymentMethod">
                <label class="form-check-label" for="upi">UPI</label>
              </div>
              <div class="form-check">
                <input class="form-check-input" type="radio" id="card" value="Card" v-model="selectedPaymentMethod">
                <label class="form-check-label" for="card">Credit/Debit Card</label>
              </div>
              <div class="form-check">
                <input class="form-check-input" type="radio" id="netbanking" value="NetBanking" v-model="selectedPaymentMethod">
                <label class="form-check-label" for="netbanking">Net Banking</label>
              </div>
            </div>
            <div v-if="selectedPaymentMethod === 'UPI'" class="mb-3 text-start">
              <label for="upiId" class="form-label">Enter UPI ID</label>
              <input type="text" id="upiId" v-model="paymentInputs.upiId" class="form-control" placeholder="example@upi">
            </div>
            <div v-if="selectedPaymentMethod === 'Card'" class="mb-3 text-start">
              <label for="cardNumber" class="form-label">Card Number</label>
              <input type="text" id="cardNumber" v-model="paymentInputs.cardNumber" class="form-control" placeholder="1234 5678 9012 3456">
              <label for="expiry" class="form-label mt-2">Expiry</label>
              <input type="text" id="expiry" v-model="paymentInputs.expiry" class="form-control" placeholder="MM/YY">
              <label for="cvv" class="form-label mt-2">CVV</label>
              <input type="password" id="cvv" v-model="paymentInputs.cvv" class="form-control" placeholder="CVV">
            </div>
            <div v-if="selectedPaymentMethod === 'NetBanking'" class="mb-3 text-start">
              <label for="bank" class="form-label">Select Bank</label>
              <select id="bank" v-model="paymentInputs.bank" class="form-select">
                <option disabled value="">Choose...</option>
                <option>State Bank of India</option>
                <option>HDFC Bank</option>
                <option>ICICI Bank</option>
                <option>Axis Bank</option>
              </select>
            </div>
            <div class="d-flex justify-content-center gap-3">
              <button class="btn btn-success px-4" :disabled="!selectedPaymentMethod" @click="payNow">
                <i class="fa-solid fa-check me-2"></i>Pay Now
              </button>
              <button class="btn btn-outline-secondary px-4" @click="closePaymentPage">
                <i class="fa-solid fa-times me-2"></i>Cancel
              </button>
            </div>
          </div>
        </div>
        <div v-if="showProcessing" class="d-flex flex-column align-items-center justify-content-center" style="min-height: 300px;">
          <div class="spinner-border text-warning mb-3" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
          <h2 class="mb-2" style="color: #b8860b;">Processing Payment...</h2>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import apiClient from "../api";

export default {
  name: "QuizCollection",
  data() {
    return {
      quizzes: [],
      showPaymentPage: false,
      showProcessing: false,
      showPaymentOptions: false,
      selectedPaymentMethod: null,
      paymentInputs: {
        upiId: "",
        cardNumber: "",
        expiry: "",
        cvv: "",
        bank: ""
      },
      filters: {
        attempted: false,
        active: false,
        upcoming: false,
        premium: false,
        free: false,
        notAttempted: false
      },
      sortKey: null,
      attempted: [],
      ordered: [],
      selectedQuizForPayment: null, // Track which quiz is being paid for
    };
  },
  computed: {
    filteredQuizzes() {
      let filtered = [...this.quizzes];
      if (this.filters.attempted || this.filters.active || this.filters.upcoming || this.filters.premium || this.filters.free || this.filters.notAttempted) {
        filtered = filtered.filter(q => {
          if (this.filters.attempted && this.attempted.includes(q.id)) return true;
          if (this.filters.active && q.status === 'Active') return true;
          if (this.filters.upcoming && q.status === 'Inactive') return true;
          if (this.filters.premium && q.premium != 'Free') return true;
          if (this.filters.free && q.premium == 'Free') return true;
          if (this.filters.notAttempted && !this.attempted.includes(q.id)) return true;
          return false;
        });
      }
      if (this.sortKey) {
        switch (this.sortKey) {
          case 'date':
            filtered.sort((a, b) => new Date(b.date) - new Date(a.date));
            break;
          case 'name-asc':
            filtered.sort((a, b) => a.title.localeCompare(b.title));
            break;
          case 'name-desc':
            filtered.sort((a, b) => b.title.localeCompare(a.title));
            break;
          case 'status':
            filtered.sort((a, b) => (a.status || '').localeCompare(b.status || ''));
            break;
        }
      }
      return filtered;
    },
    attemptedCount() {
      return this.quizzes.filter(q => this.attempted.includes(q.id)).length;
    },
    pendingCount() {
      return this.quizzes.filter(q => q.status === 'Inactive').length;
    }
  },
  methods: {
    isLocked(quiz) {
      // Premium quiz and not paid for
      return quiz.premium !== 'Free' && !this.ordered.includes(quiz.id);
    },
    handleQuizClick(quiz) {
      if (quiz.status === 'Inactive') return;
      if (quiz.premium !== 'Free' && !this.ordered.includes(quiz.id)) {
        // Not paid for premium quiz
        this.selectedQuizForPayment = quiz;
        this.showPaymentPage = true;
        this.showProcessing = false;
        this.showPaymentOptions = false;
        this.selectedPaymentMethod = null;
        this.paymentInputs = {
          upiId: "",
          cardNumber: "",
          expiry: "",
          cvv: "",
          bank: ""
        };
      } else {
        // Free or already paid
        this.fetchQuizDetails(quiz.id);
      }
    },
    closePaymentPage() {
      this.showPaymentPage = false;
      this.showProcessing = false;
      this.showPaymentOptions = false;
      this.selectedPaymentMethod = null;
      this.paymentInputs = {
        upiId: "",
        cardNumber: "",
        expiry: "",
        cvv: "",
        bank: ""
      };
      this.selectedQuizForPayment = null;
    },
    async payNow() {
      if (!this.selectedPaymentMethod) {
        alert("Please select a payment method.");
        return;
      }
      this.showProcessing = true;
      this.showPaymentOptions = false;
      try {
        // Call backend to create order and transaction
        const username = this.$route.params.username;
        const quizId = this.selectedQuizForPayment.id;
        const response = await apiClient.post(`/user/${username}/quiz/${quizId}/pay`, {
          amount: this.selectedQuizForPayment.price || 500,
          payment_mode: this.selectedPaymentMethod
        });
        // On success, add quizId to ordered and close modal
        this.fetchQuizzes(); // Refresh quizzes to update ordered status
        this.showProcessing = false;
        this.showPaymentPage = false;
        this.selectedQuizForPayment = null;
        alert("Payment successful! You can now access the premium quiz.");
      } catch (e) {
        this.showProcessing = false;
        alert("Payment failed. Please try again.");
      }
    },
    async fetchQuizDetails(quizId) {
      const username = this.$route.params.username;
      try {
        await apiClient.get(`/quiz/user/${username}/quiz/${quizId}`);
        await apiClient.post(`/quiz/user/${username}/quiz/${quizId}/visit`, {
          withCredentials: true,
        });
        this.$router.push({ name: 'QuizStartting', params: { quizId, username } });
      } catch (error) {
        console.error("Error fetching quiz details:", error);
      }
    },
    async fetchQuizzes() {
      const username = this.$route.params.username;
      try {
        const response = await apiClient.get(`/quiz/user/${username}/quiz`);
        this.quizzes = response.data.quizzes || [];
        this.attempted = response.data.attempted || [];
        this.ordered = response.data.order || [];
      } catch (error) {
        console.error("Error fetching quizzes:", error);
      }
    },
    applyFilters() {},
    resetFilters() {
      this.filters = {
        attempted: false,
        active: false,
        upcoming: false,
        premium: false,
        free: false,
        notAttempted: false
      };
    },
    setSort(key) {
      this.sortKey = key;
    },
    getSubjectImage(imageName) {
      return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
    },
  },
  async mounted() {
    await this.fetchQuizzes();
  }
};
</script>

<style scoped>
.paymentPage {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
    max-width: 800px;
}
.card-body{
    padding: 20px;
    background-color: #f8f9fa;
    border-radius: 10px;
    color: #333;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
}
.card-text {
    font-size: 16px;
    color: #555;
}
#data p {
    margin: 0;
    padding: 10px;
    border: 1px solid #ccc;
    font-size: 15px;
    border-radius: 10px;
    color: #333;
}
.card{
    border: 1px solid #ccc;
    border-radius: 10px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    transition: transform 0.2s;
    position: relative;
}
.card:hover {
    transform: scale(1.05);
}
.quizCollection {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
    align-items: stretch;
    padding: 20px;
}
.lock-overlay {
    position: absolute;
    top: 10px;
    right: 10px;
    background: rgba(255,255,255,0.8);
    border-radius: 50%;
    padding: 8px 10px;
    z-index: 2;
    pointer-events: none;
}
</style>