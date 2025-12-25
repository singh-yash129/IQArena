<template>
    <div class="search-user">
        <h3>Result : {{ user.username }}</h3>
        <div class="user-card">
            <h2>{{ user.username }}</h2>
            <p><strong>Email:</strong> {{ user.email_id }}</p>
            <p><strong>Subscription:</strong> {{ user.subscription }}</p>
            <p><strong>Account Created:</strong> {{ user.account_creation_date }}</p>
            <p><strong>Provider:</strong> {{ user.provider }}</p>
            <p><strong>Login Date:</strong> {{ user.login_date }}</p>

            <div class="section quiz-stats">
                <h3>Quiz Stats</h3>
                <p><strong>Rank:</strong> {{ user.rank }}</p>
                <p><strong>Highest Score:</strong> {{ user.highest_score }}</p>
                <p><strong>Average Score:</strong> {{ user.average_score }}</p>
                <p><strong>Quizzes Visited:</strong> {{ user.quiz_visited }}</p>
                <p><strong>Quizzes Attempted:</strong> {{ user.quiz_attempted }}</p>
                <div v-if="user.quiz_names && user.quiz_names.length">
                    <strong>Quiz Names ({{ user.quiz_names.length }}):</strong>
                    <ul>
                        <li v-for="(quiz, idx) in user.quiz_names" :key="idx">{{ quiz }}</li>
                    </ul>
                </div>
            </div>

            <div v-if="user.basic_profile" class="section">
                <h3>Basic Profile</h3>
                <p><strong>Name:</strong> {{ user.basic_profile.first_name }} {{ user.basic_profile.last_name }}</p>
                <p><strong>DOB:</strong> {{ user.basic_profile.date_of_birth }}</p>
                <p><strong>Gender:</strong> {{ user.basic_profile.gender }}</p>
                <img
                    v-if="user.basic_profile.profile_picture"
                    :src="user.basic_profile.profile_picture"
                    alt="Profile Picture"
                    class="profile-pic"
                />
            </div>

            <div v-if="user.communications" class="section">
                <h3>Communications</h3>
                <p><strong>Primary Phone:</strong> {{ user.communications.primary_phone_number }}</p>
                <p><strong>Primary Email:</strong> {{ user.communications.primary_email_id }}</p>
                <p><strong>Secondary Phone:</strong> {{ user.communications.secondary_phone_number }}</p>
                <p><strong>Secondary Email:</strong> {{ user.communications.secondary_email_id }}</p>
            </div>

            <div v-if="user.education" class="section">
                <h3>Education</h3>
                <p><strong>Level:</strong> {{ user.education.education_level }}</p>
                <p><strong>Stream:</strong> {{ user.education.education_stream }}</p>
                <p><strong>Institute:</strong> {{ user.education.education_institute }}</p>
                <p><strong>Start:</strong> {{ user.education.education_start_date }}</p>
                <p><strong>End:</strong> {{ user.education.education_end_date }}</p>
                <p><strong>Percentage:</strong> {{ user.education.education_percentage }}</p>
            </div>

            <div v-if="user.social_engagement" class="section">
                <h3>Social Engagement</h3>
                <ul>
                    <li v-for="(link, key) in user.social_engagement.social_media_link" :key="key">
                        <strong>{{ key }}:</strong>
                        <a :href="link" target="_blank">{{ link }}</a>
                    </li>
                </ul>
            </div>

            <div v-if="user.basic_settings" class="section">
                <h3>Basic Settings</h3>
                <p><strong>Screen Mode:</strong> {{ user.basic_settings.default_screen_mode }}</p>
                <p><strong>Deactivation Request:</strong> {{ user.basic_settings.deactivation_request }}</p>
                <p><strong>Deletion Request:</strong> {{ user.basic_settings.deletion_request }}</p>
            </div>

            <div v-if="user.user_activity" class="section">
                <h3>User Activity</h3>
                <p><strong>Daily Reminder:</strong> {{ user.user_activity.daily_reminder }}</p>
                <p><strong>Reminder Time:</strong> {{ user.user_activity.daily_reminder_time }}</p>
                <p><strong>Monthly Report:</strong> {{ user.user_activity.monthly_activity_report }}</p>
            </div>

            <div v-if="user.privacy" class="section">
                <h3>Privacy</h3>
                <p><strong>Profile Visibility:</strong> {{ user.privacy.profile_visibility }}</p>
                <p><strong>2FA:</strong> {{ user.privacy.two_factor_authentication }}</p>
                <p><strong>2FA Method:</strong> {{ user.privacy.two_factor_authentication_method }}</p>
            </div>

            <div v-if="user.badges && user.badges.length" class="section">
                <h3>Badges</h3>
                <ul>
                    <li v-for="badge in user.badges" :key="badge.badge_id">
                        {{ badge.badge_name }} - {{ badge.badge_description }}
                    </li>
                </ul>
            </div>

            <div v-if="user.points" class="section">
                <h3>Points</h3>
                <p><strong>Total Points:</strong> {{ user.points.total_points }}</p>
            </div>

            <div v-if="user.level" class="section">
                <h3>Level</h3>
                <p><strong>Name:</strong> {{ user.level.level_name }}</p>
                <p><strong>Description:</strong> {{ user.level.level_description }}</p>
            </div>

            <div v-if="user.notifications && user.notifications.length" class="section">
                <h3>Notifications</h3>
                <ul>
                    <li v-for="note in user.notifications" :key="note.id">{{ note.message }}</li>
                </ul>
            </div>
        </div>
    </div>
</template>

<script>
import apiClient from '../api';
export default {
    name: "SearchUser",
    data() {
        return {
            user: {}
        };
    },
    methods: {
        fetchUserData() {
            // Fetch user data from API or other source
            const userId = this.$route.params.userId;
            apiClient.get(`/admin/users/${userId}`)
                .then(response => {
                    this.user = response.data;
                })
                .catch(error => {
                    console.error("Error fetching user data:", error);
                    this.user = {};
                });
        }
    },
    mounted() {
        this.fetchUserData();
    },
    watch: {
        '$route.params.userId': 'this.fetchUserData'  
    }
};
</script>

<style scoped>
.search-user {
    padding: 2rem;
  
    font-family: 'Segoe UI', Arial, sans-serif;
}
.user-card {
    background: #fff;
    border-radius: 16px;
    box-shadow: 0 4px 24px rgba(44, 62, 80, 0.08);
    padding: 2rem 2.5rem;
}
.user-card h2 {
    color: #2980b9;
    margin-bottom: 0.5rem;
    text-align: center;
}
.section {
    margin-top: 1.5rem;
    padding-top: 1rem;
    border-top: 1px solid #e0e0e0;
}
.quiz-stats {
    background: #f7fafd;
    border-radius: 10px;
    padding: 1rem 1.5rem;
    margin-top: 1.5rem;
    border: 1px solid #d0e6f7;
}
.user-card h3 {
    color: #16a085;
    margin-bottom: 0.5rem;
}
.user-card p, .user-card li {
    font-size: 1rem;
    color: #444;
}
.profile-pic {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    margin-top: 0.5rem;
    object-fit: cover;
    border: 2px solid #2980b9;
}
ul {
    padding-left: 1.2rem;
}
</style>
