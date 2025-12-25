<template>
  <div id="card" style="justify-content: space-between;flex-wrap: wrap;padding: 30px;">
    <div class="stat-card">
      <h6><strong>Total Users</strong></h6>
      <h5>{{ total_user }}
        <span class="stat-change" style="border-color: green;">
          <i class="fa-solid fa-arrow-trend-up"></i> {{ user_incre }}
        </span>
      </h5>
      <div class="icon">
        <i class="fa-solid fa-user"></i>
      </div>
    </div>

    <div class="stat-card">
      <h6><strong>Total Quizzes</strong></h6>
      <h5>{{ total_quiz }}
        <span class="stat-change" style="color: skyblue;border-color: skyblue;">
          <i class="fa-solid fa-arrow-trend-up"></i> {{ quiz_incre }}
        </span>
      </h5>
      <div class="icon">
        <i style="color: skyblue" class="fa-brands fa-quinscape"></i>
      </div>
    </div>

    <div class="stat-card">
      <h6><strong>Total Orders</strong></h6>
      <h5>{{ total_order }}
        <span class="stat-change" style="color: orange;border-color: orange;">
          <i class="fa-solid fa-arrow-trend-up"></i> {{ order_incre }}
        </span>
      </h5>
      <div class="icon">
        <i style="color: orange" class="fa-solid fa-box"></i>
      </div>
    </div>

    <div class="stat-card">
      <h6><strong>Total Revenue</strong></h6>
      <h5>Rs. {{ total_revenue }}
        <span class="stat-change" style="color: violet;border-color: violet;">
          <i style="color: violet;" class="fa-solid fa-money-bill-trend-up"></i> {{ revenue_incre }}
        </span>
      </h5>
      <div class="icon">
        <i style="color: violet;" class="fa-solid fa-money-bill-trend-up"></i>
      </div>
    </div>
  </div>

  <div id="card" style="display: flex;flex-direction: column;gap: 0px;align-items: flex-start;">
    <div style="display: flex;align-items: center;justify-content: flex-start;gap: 20px;">
      <label for="grp">Orders :</label>
      <select name="grp" id="grp" style="padding: 10px 15px;border-radius: 10px;" @change="updateChart">
        <option value="bar">Bar</option>
        <option value="line">Line</option>
        <option value="pie">Pie</option>
        <option value="doughnut">Doughnut</option>
        <option value="radar">Radar</option>
        <option value="polarArea">Polar Area</option>
      </select>
    </div>
    <canvas id="performanceChart"></canvas>
  </div>

  <div id="card" style="display: flex;flex-direction: column;gap: 0px;align-items: flex-start;">
    <div style="display: flex;align-items: center;justify-content: flex-start;gap: 20px;">
      <label for="payG">Payments :</label>
      <select name="payG" id="payG" style="padding: 10px 15px;border-radius: 10px;" @change="updatePayG">
        <option value="line">Line</option>
        <option value="bar">Bar</option>
        <option value="pie">Pie</option>
        <option value="doughnut">Doughnut</option>
        <option value="radar">Radar</option>
        <option value="polarArea">Polar Area</option>
      </select>
    </div>
    <canvas id="payGChart"></canvas>
  </div>

  <div id="card" style="justify-content: space-between;flex-wrap: wrap;gap: 12px;">
    <h5>Transactions Report</h5>
    <table>
      <thead>
        <tr>
          <th>Transaction Id</th>
          <th>Username</th>
          <th>Payment Mode</th>
          <th>Order Id</th>
          <th>Payment Amount</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(transaction, index) in transaction_data" :key="index">
          <td>{{ transaction.transaction_id }}</td>
          <td>{{ transaction.username }}</td>
          <td>{{ transaction.payment_mode }}</td>
          <td>{{ transaction.order_id }}</td>
          <td>{{ transaction.payment_amount }}</td>
          <td>{{ transaction.status }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>


<script>
import apiClient from "../api";
import { Chart, registerables } from "chart.js";

// Register Chart.js components
Chart.register(...registerables);

export default {
  name: 'DashboardAdmin',
  data() {
    return {
      total_order: 0,
      total_quiz: 0,
      total_revenue: 0,
      total_user: 0,
      user_incre: 0,
      quiz_incre: 0,
      order_incre: 0,
      revenue_incre: 0,
      transaction_data: [],
      order_chart_data: {},
      revenue_chart_data: {},
      dataFetched: false // <--- NEW FLAG
    }
  },
  mounted() {
    const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl));

        this.$nextTick(() => { // <--- ADDED $nextTick
          if (!this.dataFetched) {
            this.fetchDashboardData(); 
          }
        });
        
        // Alternatively, if nextTick doesn't work, try a very small timeout:
        
        setTimeout(() => {
          if (!this.dataFetched) {
            this.fetchDashboardData(); 
          }
        }, 50); // Small delay of 50ms
        
      },
  methods: {
    async fetchDashboardData() {
      if (this.dataFetched) return; // <--- ADDED EARLY EXIT

      try {
        const response = await apiClient.get(`/admin/Dashboard`)

        // Extract values from the API response
        this.total_user = response.data.total_user;
        this.total_quiz = response.data.total_quiz;
        this.total_order = response.data.total_order;
        this.total_revenue = response.data.total_revenue;
        this.user_incre = response.data.user_incre;
        this.quiz_incre = response.data.quiz_incre;
        this.order_incre = response.data.order_incre;
        this.revenue_incre = response.data.revenue_incre;
        this.transaction_data = response.data.transaction_data;
        this.order_chart_data = response.data.order_chart_data;
        this.revenue_chart_data = response.data.revenue_chart_data;

        this.createPerformanceChart('bar');
        this.payGchart('line');

        this.dataFetched = true; // <--- SET FLAG AFTER SUCCESSFUL FETCH

        console.log("Dashboard Data:", response.data);
      } catch (error) {
        console.error("Dashboard Fetch Error:", error);
        // Optionally handle authentication errors here, e.g., redirect to login
        if (error.response && error.response.status === 401) {
          console.log("Authentication failed, redirecting to admin login...");
          // You might want to clear token from localStorage and redirect
          localStorage.removeItem('token');
          this.$router.push('/admin/login');
        }
      }
    },

    payGchart(type) {
      const ctx = document.getElementById("payGChart").getContext("2d");

      if (this.payGChartInstance) {
        this.payGChartInstance.destroy();
      }

      this.payGChartInstance = new Chart(ctx, {
        type: type,
        data: {
          labels: Object.keys(this.revenue_chart_data), // Months
          datasets: [
            {
              label: "Payment Data",
              data: Object.values(this.revenue_chart_data), // Revenue Data
              backgroundColor: this.getBackgroundColors(type),
              borderColor: this.getBorderColors(type),
              borderWidth: 2,
              tension: 0.4,
              pointBackgroundColor: "rgba(231, 76, 60, 1)",
            },
          ],
        },
        options: this.getChartOptionnns(type),
      });
    },

    updatePayG(event) {
      const selectedType = event.target.value;
      this.payGchart(selectedType);
    },

    createPerformanceChart(type) {
      const ctx = document.getElementById("performanceChart").getContext("2d");

      if (this.chart) {
        this.chart.destroy();
      }

      this.chart = new Chart(ctx, {
        type: type,
        data: {
          labels: Object.keys(this.order_chart_data), // Months
          datasets: [
            {
              label: "Order History",
              data: Object.values(this.order_chart_data), // Order Data
              backgroundColor: this.getBackgroundColors(type),
              borderColor: this.getBorderColors(type),
              borderWidth: 2,
              tension: 0.4,
              pointBackgroundColor: "rgba(46, 204, 113, 1)",
            },
          ],
        },
        options: this.getChartOptions(type),
      });
    },

    updateChart(event) {
      const selectedType = event.target.value;
      this.createPerformanceChart(selectedType);
    },

    getBackgroundColors(type) {
      // Return appropriate background colors based on chart type
      if (type === "pie" || type === "doughnut" || type === "polarArea") {
        return [
          "rgba(108, 92, 231, 0.6)",
          "rgba(46, 204, 113, 0.6)",
          "rgba(241, 196, 15, 0.6)",
          "rgba(231, 76, 60, 0.6)",
          "rgba(52, 152, 219, 0.6)",
          "rgba(155, 89, 182, 0.6)",
          "rgba(26, 188, 156, 0.6)",
          "rgba(52, 73, 94, 0.6)",
          "rgba(243, 156, 18, 0.6)",
          "rgba(192, 57, 43, 0.6)",
          "rgba(22, 160, 133, 0.6)",
          "rgba(39, 174, 96, 0.6)",
        ];
      }
      return "rgba(108, 92, 231, 0.2)"; // Default color for other chart types
    },

    getBorderColors(type) {
      // Return appropriate border colors based on chart type
      if (type === "pie" || type === "doughnut" || type === "polarArea") {
        return [
          "rgba(108, 92, 231, 1)",
          "rgba(46, 204, 113, 1)",
          "rgba(241, 196, 15, 1)",
          "rgba(231, 76, 60, 1)",
          "rgba(52, 152, 219, 1)",
          "rgba(155, 89, 182, 1)",
          "rgba(26, 188, 156, 1)",
          "rgba(52, 73, 94, 1)",
          "rgba(243, 156, 18, 1)",
          "rgba(192, 57, 43, 1)",
          "rgba(22, 160, 133, 1)",
          "rgba(39, 174, 96, 1)",
        ];
      }
      return "rgba(108, 92, 231, 1)"; // Default border color
    },

    getChartOptions(type) {
      // Return chart options based on the type
      const commonOptions = {
        responsive: true,
        plugins: {
          legend: {
            display: true,
            position: "top",
          },
          tooltip: {
            enabled: true,
            mode: 'index',
            intersect: false,
          },
          title: {
            display: true,
            text: 'Order Data',
          },
          datalabels: {
            display: true,
            color: 'white',
            backgroundColor: 'rgba(0, 0, 0, 0.7)',
            borderRadius: 3,
            font: {
              weight: 'bold',
            },
          },
        },
      };

      // Add specific options for certain chart types
      if (type === "line" || type === "bar") {
        return {
          ...commonOptions,
          scales: {
            x: {
              title: {
                display: true,
                text: "Months",
              },
            },
            y: {
              title: {
                display: true,
                text: "Orders",
              },
              beginAtZero: true,
            },
          },
        };
      } else if (type === "bubble" || type === "scatter") {
        return {
          ...commonOptions,
          scales: {
            x: { beginAtZero: true },
            y: { beginAtZero: true },
          },
        };
      }

      return commonOptions; // Default options
    },

    getChartOptionnns(type) {
      // Return chart options based on the type
      const commonOptions = {
        responsive: true,
        plugins: {
          legend: {
            display: true,
            position: "top",
          },
          tooltip: {
            enabled: true,
            mode: 'index',
            intersect: false,
          },
          title: {
            display: true,
            text: 'Transaction Data',
          },
          datalabels: {
            display: true,
            color: 'white',
            backgroundColor: 'rgba(0, 0, 0, 0.7)',
            borderRadius: 3,
            font: {
              weight: 'bold',
            },
          },
        },
      };

      // Add specific options for certain chart types
      if (type === "line" || type === "bar") {
        return {
          ...commonOptions,
          scales: {
            x: {
              title: {
                display: true,
                text: "Months",
              },
            },
            y: {
              title: {
                display: true,
                text: "Payments",
              },
              beginAtZero: true,
            },
          },
        };
      } else if (type === "bubble" || type === "scatter") {
        return {
          ...commonOptions,
          scales: {
            x: { beginAtZero: true },
            y: { beginAtZero: true },
          },
        };
      }

      return commonOptions; // Default options
    },
  },

  beforeUnmount() { // Changed from beforeDestroy for Vue 3
    // Destroy chart instance to prevent memory leaks
    if (this.chart) {
      this.chart.destroy();
    }
    if (this.payGChartInstance) {
      this.payGChartInstance.destroy();
    }
  }
};
</script>


<style scoped>
table {
  width: 100%;
  display: table;
  border-collapse: collapse;
  border: 1px solid #ddd;
}

thead {
  background-color: #f4f4f4;
  position: sticky;
  top: 0;
  z-index: 1;
}

tbody {
  display: block;
  max-height: 250px;
  /* Adjust the height as needed */
  overflow-y: auto;
  overflow-x: hidden;
  width: 100%;
}

tbody::-webkit-scrollbar {
  display: none;
}

tr {
  display: table;
  table-layout: fixed;
  width: 100%;
}

th,
td {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: center;
}

tbody tr:hover {
  background-color: #a9dfb7;
}

th {
  background-color: #f8f8f8;
}

.stat-card {
  position: relative;
  background-color: #f9f9f9;
  padding: 20px;
  border-radius: 15px;
  box-shadow: 4px 4px 15px rgba(142, 68, 173, 0.3);
  width: 270px;
  padding-left: 40px;
  text-align: left;
  color: #333;
  border: 2px solid #ddd;
  transition: all 0.3s ease-in-out;
}

.stat-card:hover {
  background-color: #f1f2f6;
  transform: scale(1.05);
  box-shadow: 6px 6px 20px rgba(0, 0, 0, 0.3);
}

.stat-change {
  display: inline-flex;
  align-items: center;
  border: 1px solid grey;
  gap: 6px;
  margin-left: 10px;
  padding: 4px 8px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.2);
  font-weight: bold;
  color: green;
}

.icon {
  position: absolute;
  top: -15px;
  left: -15px;
  background: white;
  padding: 10px;
  border-radius: 10%;
  box-shadow: 2px 2px 10px rgba(0, 0, 0, 0.2);
}

.icon i {
  font-size: 24px;
  color: green;
}



#history {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 30px;
  justify-content: flex-start;

}

.custom-tooltip {
  --bs-tooltip-bg: var(--bd-violet-bg);
  --bs-tooltip-color: var(--bs-white);
}

#box {
  display: flex;
  align-items: center;
  text-emphasis: transparent;
  gap: 20px;
  width: 350px;
  height: 300px;
  flex-direction: column;
  padding: 20px;
  border-radius: 20px;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
}

#box img {
  width: 325px;
  height: 120px;
  border-radius: 10px;
  object-fit: cover;
}

#box h5 {
  margin: 0px;
  text-align: center;

}

#data {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

#more {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 5px;
}


#box button {
  background-color: #007BFF;
  /* Button color */
  color: #fff;
  /* White text */
  border: none;
  border-radius: 5px;
  padding: 10px 15px;
  font-size: 14px;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  /* Space between text and icon */
  transition: background-color 0.3s ease;
  /* Smooth hover effect */
}

#box button i {
  font-size: 16px;
  /* Icon size */
}

#box button:hover {
  background-color: #0056b3;
  /* Darker blue on hover */
}

.contribution-graph {
  display: grid;
  gap: 5px;
  margin-left: 10px;
  justify-content: center;
  align-items: center;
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
  width: 10px;
  height: 10px;
  margin: 2px;
  border: 1px solid #a4a5a5;
  border-radius: 2px;
  cursor: pointer;
  background-color: #ebedf0;
  /* Default background */
}

.day.high {
  background-color: #216e39;
}

.day.medium {
  background-color: #40c463;
}

.day.low {
  background-color: #9be9a8;
}

.day.none {
  background-color: #ebedf0;
}

/* Hover details container */
.cards {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  padding: 20px;
  width: 100px;
  height: 100px;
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
  font-size: 2em;
  color: #4CAF50;
  margin-bottom: 1px;
}

canvas {
  margin: 20px 0;
  max-width: 100%;
  max-height: 300px;
}

#card {
  padding: 20px;
  background: #f1f2f6;
  border-radius: 15px;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
  display: flex;
  align-items: center;
  gap: 50px;
  margin-bottom: 20px;
}

#pic img {
  width: 180px;
  height: 180px;
  border-radius: 50%;
  object-fit: cover;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
}

#pic {
  display: flex;
  flex-direction: column;
  align-items: center;
  border-right: 2px solid grey;
  width: 600px;

}

#details {
  display: flex;
  flex-direction: column;
  border-right: 2px solid grey;

  width: 600px;

}

#details p {
  margin-bottom: 0px;
}

#other {
  border-right: none;
  padding-right: 0;
  display: flex;
  align-items: center;
  justify-content: flex-start;
  flex-wrap: wrap;
  gap: 20px;
}

#card p {
  font-size: 1rem;
  color: #636e72;
  margin: 10px;
}
</style>