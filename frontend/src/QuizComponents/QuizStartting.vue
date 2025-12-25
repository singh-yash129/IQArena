<template>
    <div class="quiz-container">
        <div class="quiz-header">
            <img :src="getSubjectImage(quiz.subject.image)" alt="Subject Image" class="quiz-image" />
            <h2 class="quiz-title">{{ quiz.title }}</h2>
        </div>
        <div class="quiz-info">
            <p class="quiz-description"><strong>Description:</strong> <span>{{ quiz.description }}</span></p>
            <div class="quiz-meta">
                <span class="quiz-duration"><strong>Duration:</strong> {{ quiz.duration }} minutes</span>
                <span class="quiz-questions"><strong>Questions:</strong> {{ quiz.question_count }}</span>
                <span class="quiz-status"><strong>Status:</strong> {{ quiz.status }}</span>
            </div>
        </div>
        <div class="quiz-details">
            <div class="subject-details">
                <h4>Subject Details</h4>
                <ul>
                    <li><strong>Subject:</strong>  {{ quiz.subject.subject_name }} </li>
                    <li><strong>Level:</strong>  {{ quiz.subject.level }} </li>
                    <li><strong>Description:</strong>  {{ quiz.subject.description }} </li>
                </ul>
            </div>
            <div class="chapter-details">
                <h4>Chapter Details</h4>
                <ul>
                    <li><strong>Chapter:</strong>  {{ quiz.chapter.chapter_name }} </li>
                    <li><strong>Description:</strong>  {{ quiz.chapter.description }} </li>
                </ul>
            </div>
        </div>
        <div id="term-cond">
            <p>
                <span><input type="checkbox" name="terms" id="terms" required></span>
                By starting this quiz, you agree to our <a href="/terms" target="_blank">Terms and Conditions</a> and <a href="/privacy" target="_blank">Privacy Policy</a>.
            </p>
            <ol>
                <li>Ensure you have a stable internet connection.</li>
                <li>Read each question carefully before answering.</li>
                <li>Once started, you cannot pause the quiz.</li>
                <li>All questions must be answered to submit the quiz.</li>
            </ol>
            <p>
                <strong>Note:</strong> This quiz is designed to test your knowledge and understanding of the subject matter. Please ensure you are prepared before starting.
            </p>
            <div style="display: flex; gap: 10px; align-items: center; padding: 10px;">
                <input type="text" name="" id="" placeholder="Enter your name" required>
                <span><button class="btn btn-success" @click="startQuiz(quiz.id)">Start Quiz</button></span>
            </div>
        </div>
    </div>
</template>
<script>
import apiClient from "../api";
export default {
    data() {
        return {
            quiz: {},
          
            
        };
    },
    methods: {
        // Methods can be added here if needed
        startQuiz(quizId) {
            const nameInput = document.querySelector('#term-cond input[type="text"]');
            if (!nameInput.value.trim()) {
            alert("Please enter your name before starting the quiz.");
            return;
            }
            if (document.getElementById("terms").checked) {
            this.$router.push({ name: 'QuizTest', params: { quizId, username: this.$route.params.username, name: nameInput.value.trim() } });
            } else {
            alert("You must agree to the terms and conditions before starting the quiz.");
            }
        },
        getSubjectImage(imageName) {
            return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
        },
   
        async fetchQuizDetails() {
            const quizId = this.$route.params.quizId;
            const username = this.$route.params.username;
            try {
                const response = await apiClient.get(`/quiz/user/${username}/quiz/${quizId}`);
                this.quiz = response.data.quiz || {};
               
            } catch (error) {
                console.error("Error fetching quiz details:", error);
            }
        }
    },
    async mounted() {
        await this.fetchQuizDetails();
    },
    watch: {
        '$route.params.quizId': 'fetchQuizDetails'
    }
}
</script>
<style scoped>
#term-cond {
    margin-top: 1.5rem;
    padding: 1rem;
    background-color: #f8f9fa;
    border-radius: 8px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    border-left: 3px solid #2980b9;
}
#term-cond p {
    margin: 0.5rem 0;
    font-size: 1rem;
    color: #333;
}
#term-cond ol {
    margin: 0.5rem 0;
    padding-left: 1.5rem;
    font-size: 0.9rem;
    color: #555;
}
#term-cond input[type="checkbox"] {
    margin-right: 0.5rem;
}
#term-cond input[type="text"] {
    width: 80%;
    padding: 10px;

    border: 1px solid #ccc;
    border-radius: 8px;  
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    border-left: 3px solid #2980b9;
    transition: border-color 0.3s ease;


}
#term-cond input[type="text"]:focus {
    border-color: #2980b9;
    outline: none;
}

.quiz-container { 
    border-radius: 12px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.quiz-header {
    display: flex;
    align-items: center;
    flex-direction: column;
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.quiz-image {
    width: 100%;
    height: 300px;
    padding: 5px;
    object-fit: fill;
    border-radius: 12px;
    border: 2px solid #eee;
    border-bottom: 3px solid #98148f ;
}
.quiz-title {
    font-size: 2rem;
    color: #070809;
    margin: 0;
    border-radius: 8px;
    padding: 0.5rem;
  
    border-bottom: 3px solid #2980b9;
}
.quiz-info {
    margin-bottom: 1.5rem;
    border-radius: 8px;
    padding: 1rem;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    border-left: 3px solid #2980b9;
}
.quiz-description {
    font-size: 1.1rem;
    color: #555;
}
.quiz-meta {
    display: flex;
    gap: 2rem;
    margin-top: 0.5rem;
}
.quiz-details {
    display: flex;
    gap: 2rem;
    margin-top: 1.5rem;

}
.subject-details, .chapter-details {
    flex: 1;
    background: #f9f9f9;
    border-radius: 8px;
    padding: 1rem;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    border-left: 3px solid #2980b9;
}
.subject-details h4, .chapter-details h4 {
    margin-top: 0;
    color: #2980b9;
}
ul {
    list-style: none;
    padding: 0;
    margin: 0;
}
li {
    margin-bottom: 0.5rem;
}
</style>