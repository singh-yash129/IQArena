<template>
    <div class="earnings-container">
        <h2 class="main-title">Earnings Overview</h2>
        <div class="charts">
            <div>
                <h6>Bar Chart: Earnings per Quiz</h6>
                <canvas id="barChart"></canvas>
            </div>
            <div>
                <h6>Pie Chart: Earnings Distribution</h6>
                <canvas id="pieChart"></canvas>
            </div>
            <div>
                <h6>Line Chart: Earnings Over Time</h6>
                <canvas id="lineChart"></canvas>
            </div>
        </div>

        <div class="table-card">
            <div class="table-header">
                <h6>Earnings by Quiz</h6>
                <button class="export-btn" @click="exportCSVQuiz">Export as CSV</button>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Quiz Name</th>
                        <th>Total Earnings</th>
                        <th>Transactions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="row in earningsByQuiz" :key="row.quiz_name">
                        <td>{{ row.quiz_name }}</td>
                        <td>{{ row.total_amount.toFixed(2) }}</td>
                        <td>{{ row.count }}</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="table-card">
            <div class="table-header">
                <h6>Orders</h6>
                <button class="export-btn" @click="exportCSVOrders">Export as CSV</button>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Order ID</th>
                        <th>Quiz Name</th>
                        <th>Status</th>
                        <th>Date</th>
                        <th>User</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="order in orders" :key="order.order_id">
                        <td>{{ order.order_id }}</td>
                        <td>{{ order.quiz_name }}</td>
                        <td>{{ order.status }}</td>
                        <td>{{ formatDate(order.timestamp) }}</td>
                        <td>{{ order.user_id }}</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="table-card">
            <div class="table-header">
                <h6>Transactions</h6>
                <button class="export-btn" @click="exportCSVTransactions">Export as CSV</button>
            </div>
            <table>
                <thead>
                    <tr>
                        <th>Transaction ID</th>
                        <th>Order ID</th>
                        <th>Amount</th>
                        <th>Status</th>
                        <th>Payment Mode</th>
                        <th>Date</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="tx in transactions" :key="tx.transaction_id">
                        <td>{{ tx.transaction_id }}</td>
                        <td>{{ tx.order_id }}</td>
                        <td>{{ tx.amount }}</td>
                        <td>{{ tx.status }}</td>
                        <td>{{ tx.payment_mode }}</td>
                        <td>{{ formatDate(tx.timestamp) }}</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<script>
import { ref, computed, nextTick } from 'vue'
import Chart from 'chart.js/auto'
import apiClient from '../api'
export default {
    data() {
        return {
            earnings: [],
            orders: [],
            transactions: [],
            barChart: null,
            pieChart: null,
            lineChart: null
        }
    },
    computed: {
        earningsByQuiz() {
            const map = {}
            this.earnings.forEach(e => {
                if (!map[e.quiz_name]) {
                    map[e.quiz_name] = { quiz_name: e.quiz_name, total_amount: 0, count: 0 }
                }
                map[e.quiz_name].total_amount += Number(e.amount)
                map[e.quiz_name].count += 1
            })
            return Object.values(map)
        },
        earningsByDate() {
            const map = {}
            this.earnings.forEach(e => {
                const date = e.timestamp.split('T')[0]
                if (!map[date]) map[date] = 0
                map[date] += Number(e.amount)
            })
            return Object.entries(map).sort((a, b) => a[0].localeCompare(b[0]))
        }
    },
    methods: {
        async fetchEarnings() {
            const res = await apiClient.get('/admin/earnings')
            this.earnings = Array.isArray(res) ? res : (res.data || [])
        },
        async fetchOrders() {
            const res = await apiClient.get('/admin/orders')
            this.orders = Array.isArray(res) ? res : (res.data || [])
        },
        async fetchTransactions() {
            const res = await apiClient.get('/admin/transactions')
            this.transactions = Array.isArray(res) ? res : (res.data || [])
        },
        exportCSVQuiz() {
            const headers = ['Quiz Name', 'Total Earnings', 'Transactions']
            const rows = this.earningsByQuiz.map(e => [
                e.quiz_name, e.total_amount.toFixed(2), e.count
            ])
            this.exportCSV(headers, rows, 'earnings_by_quiz.csv')
        },
        exportCSVOrders() {
            const headers = ['Order ID', 'Quiz Name', 'Status', 'Date', 'User']
            const rows = this.orders.map(o => [
                o.order_id, o.quiz_name, o.status, this.formatDate(o.timestamp), o.user_id
            ])
            this.exportCSV(headers, rows, 'orders.csv')
        },
        exportCSVTransactions() {
            const headers = ['Transaction ID', 'Order ID', 'Amount', 'Status', 'Payment Mode', 'Date']
            const rows = this.transactions.map(t => [
                t.transaction_id, t.order_id, t.amount, t.status, t.payment_mode, this.formatDate(t.timestamp)
            ])
            this.exportCSV(headers, rows, 'transactions.csv')
        },
        exportCSV(headers, rows, filename) {
            let csvContent = 'data:text/csv;charset=utf-8,'
            csvContent += headers.join(',') + '\n'
            rows.forEach(row => {
                csvContent += row.join(',') + '\n'
            })
            const encodedUri = encodeURI(csvContent)
            const link = document.createElement('a')
            link.setAttribute('href', encodedUri)
            link.setAttribute('download', filename)
            document.body.appendChild(link)
            link.click()
            document.body.removeChild(link)
        },
        formatDate(ts) {
            if (!ts) return ''
            const d = new Date(ts)
            return d.toLocaleDateString() + ' ' + d.toLocaleTimeString()
        },
        renderCharts() {
            if (this.barChart) this.barChart.destroy()
            if (this.pieChart) this.pieChart.destroy()
            if (this.lineChart) this.lineChart.destroy()

            const barCtx = document.getElementById('barChart')
            this.barChart = new Chart(barCtx, {
                type: 'bar',
                data: {
                    labels: this.earningsByQuiz.map(e => e.quiz_name),
                    datasets: [{
                        label: 'Total Earnings',
                        data: this.earningsByQuiz.map(e => e.total_amount),
                        backgroundColor: 'rgba(54, 162, 235, 0.5)'
                    }]
                }
            })

            const pieCtx = document.getElementById('pieChart')
            this.pieChart = new Chart(pieCtx, {
                type: 'pie',
                data: {
                    labels: this.earningsByQuiz.map(e => e.quiz_name),
                    datasets: [{
                        label: 'Earnings Share',
                        data: this.earningsByQuiz.map(e => e.total_amount),
                        backgroundColor: [
                            'rgba(255, 99, 132, 0.5)',
                            'rgba(54, 162, 235, 0.5)',
                            'rgba(255, 206, 86, 0.5)',
                            'rgba(75, 192, 192, 0.5)',
                            'rgba(153, 102, 255, 0.5)',
                            'rgba(255, 159, 64, 0.5)'
                        ]
                    }]
                }
            })

            const lineCtx = document.getElementById('lineChart')
            this.lineChart = new Chart(lineCtx, {
                type: 'line',
                data: {
                    labels: this.earningsByDate.map(e => e[0]),
                    datasets: [{
                        label: 'Earnings Over Time',
                        data: this.earningsByDate.map(e => e[1]),
                        fill: false,
                        borderColor: 'rgba(75, 192, 192, 1)',
                        tension: 0.1
                    }]
                }
            })
        }
    },
    async mounted() {
        await this.fetchEarnings()
        await this.fetchOrders()
        await this.fetchTransactions()
        await nextTick()
        this.renderCharts()
    }
}
</script>

<style scoped>
.earnings-container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 2rem 1rem;
}
.main-title {
    text-align: center;
    margin-bottom: 2rem;
    font-size: 2.2rem;
    color: #2d3a4b;
    letter-spacing: 1px;
}
.charts {
    display: flex;
    flex-wrap: wrap;
    gap: 2rem;
    margin-bottom: 2rem;
}
.charts > div {
    flex: 1 1 300px;
    background: #f9f9f9;
    border-radius: 12px;
    padding: 1rem;
    box-shadow: 0 2px 8px #0001;
    min-width: 280px;
}
.table-card {
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 4px 16px #0002;
    margin-bottom: 2rem;
    padding: 1.5rem 1rem;
    transition: box-shadow 0.2s;
}
.table-card:hover {
    box-shadow: 0 8px 24px #0003;
}
.table-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
}
.export-btn {
    background: linear-gradient(90deg, #4f8cff 0%, #38e8ff 100%);
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 0.5rem 1.2rem;
    font-weight: bold;
    cursor: pointer;
    transition: background 0.2s;
    box-shadow: 0 2px 8px #4f8cff22;
}
.export-btn:hover {
    background: linear-gradient(90deg, #38e8ff 0%, #4f8cff 100%);
}
table {
    width: 100%;
    border-collapse: collapse;
    background: #fff;
    font-size: 1rem;
}
th, td {
    border: 1px solid #e0e0e0;
    padding: 0.7rem 0.5rem;
    text-align: left;
}
th {
    background: #f0f6ff;
    color: #2d3a4b;
    font-weight: 600;
}
tr:nth-child(even) td {
    background: #f9fbff;
}
</style>