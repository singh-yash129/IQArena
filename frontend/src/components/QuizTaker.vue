<template>
<div v-if="loading" class="loading-container">
      <div id="page">
        <div id="containr">
            <div id="ring"></div>
            <div id="ring"></div>
            <div id="ring"></div>
            <div id="ring"></div>
            <div  id="limi"><img :src="logo" alt=""></div>
        </div>
</div>
</div>
    <div v-else class="quizContainer">
        <button @click="startTest" style="display: none;">Start Test</button>

        <div id="section_1">
            <p><strong>Violation: </strong><span
                    style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px;">{{ violationCount }}</span>
            </p>
            <h5 style="font-weight: bold;">{{ quizDetails.title }}</h5>
            <button class="btn btn-danger" style="display: flex;align-items: center;gap: 10px;" @click="leaveTest()">
                <i class="fa-solid fa-sign-out"></i>Exit
            </button>
        </div>

        <div id="section_2">
            <div id="intro">
                <i class="fa-solid fa-circle-info" style="font-size: 18px;"></i>
                <span>
                    <p>Subject | Level :
                        <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px;">
                            {{ quizDetails.subject?.subject_name }} | {{ quizDetails.subject?.level }}
                        </span>
                    </p>
                    <p>Total Question :
                        <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px; margin-right: 10px;">
                            {{ quizDetails.question_count }}
                        </span>
                        Duration :
                        <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px;">
                            {{ quizDetails.duration }} Minutes
                        </span>
                    </p>
                </span>
            </div>
            <div id="intro">
                <span>
                    <p>Answered : <span style="padding: 5px;border: 1px solid green; border-radius: 20px; margin-right: 10px;">{{ answeredCount }}</span>
                       Unanswered : <span style="padding: 5px;border: 1px solid red; border-radius: 20px;">{{ unansweredCount }}</span>
                    </p>
                    <p>Not Visited : <span style="padding: 5px;border: 1px solid grey; border-radius: 20px; margin-right: 10px;">{{ notVisitedCount }}</span>
                       Marked as Review: <span style="padding: 5px;border: 1px solid blue; border-radius: 20px;">{{ markedViewedCount }}</span>
                    </p>
                </span>
            </div>
            <p>Time left: <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px; font-weight: bold;">{{ timeLeftDisplay }}</span></p>
        </div>

        <div class="panel-header">
            <div class="panel-header_1">
                <h5>Question No : <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px; font-weight: bold;">{{ currentQuestion }}</span></h5>
                <p>Time Taken : <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px; font-size: 17px; font-weight: bold;">{{ timeTakenDisplay }}</span></p>
            </div>
            <div class="panel-header_2">
                <table style="width: 100%; text-align: center;">
                    <tr>
                        <td><h6 :class="{ active: activeTab === 'instruction' }" @click="openTab('instruction')" style="cursor: pointer;"><i class="fa-solid fa-circle-info"></i> Instructions</h6></td>
                        <td><h6 :class="{ active: activeTab === 'detail' }" @click="openTab('detail')" style="cursor: pointer;"><i class="fa-solid fa-circle-info"></i> Details</h6></td>
                        <td><h6 :class="{ active: activeTab === 'question' }" @click="openTab('question')" style="cursor: pointer;"><i class="fa-solid fa-circle-info"></i> Questions</h6></td>
                    </tr>
                </table>
            </div>
        </div>

        <div class="panel">
            <div id="panel_1">
                <div class="panel-body" style="height: 80vh;">
                    <div id="ques_area" v-if="quizDetails.questions && quizDetails.questions.length">
                        <p>{{ quizDetails.questions[currentQuestion - 1].text }}</p>
                        <ul v-if="quizDetails.questions[currentQuestion - 1].type !== 'text'">
                            <li v-for="(option, idx) in quizDetails.questions[currentQuestion - 1].options" :key="idx">
                                {{ option.label }}) {{ option.text }}
                            </li>
                        </ul>
                    </div>

                    <div id="ans_area">
                         <div style="display: flex;align-items: center;gap: 20px;">
                            <p>Selected Answer:
                                <span style="padding: 5px;border: 1px solid gainsboro; border-radius: 20px; font-weight: bold;">
                                     <template v-if="quizDetails.questions[currentQuestion - 1]?.type === 'checkbox'">
                                        {{ selectedAnswerArr.length > 0 ? selectedAnswerArr.join(', ') : 'None' }}
                                    </template>
                                    <template v-else>
                                        {{ (selectedAnswer !== null && selectedAnswer !== '') ? selectedAnswer : 'None' }}
                                    </template>
                                </span>
                            </p>
                        </div>
                    </div>

                    <div id="option_text_area_selector" v-if="quizDetails.questions && quizDetails.questions.length">
                        <!-- Radio Button Options -->
                        <template v-if="quizDetails.questions[currentQuestion - 1].type === 'radio'">
                            <label class="form-check" v-for="(option, idx) in quizDetails.questions[currentQuestion - 1].options" :key="'radio-' + idx">
                                <input type="radio" :id="'option' + option.label" name="answer" :value="option.label" v-model="selectedAnswer" />
                                <span>Option {{ option.label }}</span>
                            </label>
                        </template>

                        <!-- Checkbox Options -->
                        <template v-if="quizDetails.questions[currentQuestion - 1].type === 'checkbox'">
                             <label class="form-check" v-for="(option, idx) in quizDetails.questions[currentQuestion - 1].options" :key="'checkbox-' + idx">
                                <input type="checkbox" :id="'option' + option.label" :value="option.label" v-model="selectedAnswerArr" />
                                <span>Option {{ option.label }}</span>
                            </label>
                        </template>
                        
                        <!-- Text Area -->
                        <div class="form-check" v-if="quizDetails.questions[currentQuestion - 1].type === 'text'">
                            <textarea class="form-control" v-model="selectedAnswer" placeholder="Type your answer here"></textarea>
                        </div>
                    </div>
                </div>
            </div>
            <div id="panel_2">
                 <div class="panel-body-questions" v-if="activeTab === 'question'" style="background: linear-gradient(135deg, #fdf6e3 0%, #f5f5f5 100%); border-radius: 8px; box-shadow: 0 2px 8px rgba(241, 196, 15, 0.07); padding: 32px; margin-bottom: 24px;">
                    <h3 style="font-weight: bold; color: #f39c12; margin-bottom: 18px;">
                        <i class="fa-solid fa-question-circle" style="color: #e67e22; margin-right: 8px;"></i>Quiz Questions Overview
                    </h3>
                    <div style="margin-bottom: 18px;">
                        <span style="font-weight: bold; margin-right: 8px;">Go to Question:</span>
                        <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 20px;">
                            <button v-for="n in quizDetails.question_count" :key="n" @click="goToQuestion(n)" :style="getQuestionButtonStyle(n)">
                                {{ n }}
                            </button>
                        </div>
                    </div>
                    <!-- This is where the instructions/details for the question panel would go -->
                <ul style="list-style: none; padding: 0; margin-bottom: 24px;">
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #f39c12; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-1"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Multiple Choice:</strong> Select the correct option
                                from four choices.</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #e67e22; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-2"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Instant Feedback:</strong> See your selected and
                                correct answers after submission.</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #f1c40f; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-3"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Explanations:</strong> Detailed explanations provided
                                for each question.</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #d35400; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-4"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Review:</strong> Navigate between questions to review
                                your answers.</span>
                        </li>
                    </ul>
                    <div
                        style="background: #fef9e7; border-left: 4px solid #f39c12; padding: 18px 24px; border-radius: 8px;">
                        <h4 style="color: #f39c12; margin-bottom: 8px;">
                            <i class="fa-solid fa-lightbulb" style="margin-right: 8px;"></i>
                            Pro Tips
                        </h4>
                        <ul style="padding-left: 18px; font-size: 16px;">
                            <li>Read each question thoroughly before answering.</li>
                            <li>Use the navigation panel to jump to any question.</li>
                            <li>Flag questions for review if unsure.</li>
                            <li>Check explanations to enhance your understanding.</li>
                        </ul>
                    </div>
                </div>
                <div class="panel-body-details" v-if="activeTab === 'detail'"
                    style="background: linear-gradient(135deg, #f0f9ff 0%, #eaf6fb 100%); border-radius: 8px; box-shadow: 0 2px 8px rgba(44, 62, 80, 0.07); padding: 32px; margin-bottom: 24px;">
                    <h3 style="font-weight: bold; color: #2c3e50; margin-bottom: 18px;">
                        <i class="fa-solid fa-circle-info" style="color: #2980b9; margin-right: 8px;"></i>
                        Quiz Details
                    </h3>
                    <ul style="list-style: none; padding: 0; margin-bottom: 24px;">
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #2980b9; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-book"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Subject:</strong> {{ quizDetails.subject.subject_name }}</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #16a085; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-layer-group"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Level:</strong> {{ quizDetails.subject.level }}</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #e67e22; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-list-ol"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Total Questions:</strong> {{ quizDetails.question_count }}</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #c0392b; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-clock"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Duration:</strong> {{ quizDetails.duration }} Minutes</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #8e44ad; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                <i class="fa-solid fa-star"></i>
                            </span>
                            <span style="font-size: 17px;"><strong>Passing Score:</strong> 70%</span>
                        </li>
                    </ul>
                    <div
                        style="background: #f9ebea; border-left: 4px solid #c0392b; padding: 18px 24px; border-radius: 8px;">
                        <h4 style="color: #c0392b; margin-bottom: 8px;">
                            <i class="fa-solid fa-info-circle" style="margin-right: 8px;"></i>
                            Additional Information
                        </h4>
                        <ul style="padding-left: 18px; font-size: 16px;">
                            <li>Each question carries equal marks.</li>
                            <li>Negative marking is not applicable.</li>
                            <li>Results will be displayed after submission.</li>
                            <li>Contact your instructor for any queries.</li>
                        </ul>
                    </div>
                </div>
                <div class="panel-body-instructions" v-if="activeTab === 'instruction'"
                    style="background: linear-gradient(135deg, #e3f0ff 0%, #f8f9fa 100%); border-radius: 0px; box-shadow: 0 2px 8px rgba(0,0,0,0.07); padding: 32px;">
                    <h3 style="font-weight: bold; color: #2c3e50; margin-bottom: 18px;">
                        <i class="fa-solid fa-circle-info" style="color: #3498db; margin-right: 8px;"></i>
                        Quiz Instructions
                    </h3>
                    <ul style="list-style: none; padding: 0; margin-bottom: 24px;">
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #3498db; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                1
                            </span>
                            <span style="font-size: 17px;">Read each question carefully before answering.</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #e67e22; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                2
                            </span>
                            <span style="font-size: 17px;">Select the most appropriate answer from the given
                                options.</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #27ae60; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                3
                            </span>
                            <span style="font-size: 17px;">You can review and change your answers before
                                submitting.</span>
                        </li>
                        <li style="margin-bottom: 14px; display: flex; align-items: center;">
                            <span
                                style="background: #9b59b6; color: #fff; border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-weight: bold; margin-right: 12px;">
                                4
                            </span>
                            <span style="font-size: 17px;">Do not refresh or close the browser during the quiz.</span>
                        </li>
                    </ul>
                    <div
                        style="background: #f6eaf8; border-left: 4px solid #9b59b6; padding: 18px 24px; border-radius: 8px; margin-bottom: 18px;">
                        <h4 style="color: #9b59b6; margin-bottom: 8px;">
                            <i class="fa-solid fa-file-lines" style="margin-right: 8px;"></i>
                            Quiz Details
                        </h4>
                        <ul style="padding-left: 18px; font-size: 16px;">
                            <li><strong>Total Questions:</strong> {{ quizDetails.question_count }}</li>
                            <li><strong>Points per Question:</strong> 1</li>
                            <li><strong>Total Duration:</strong> {{ quizDetails.duration }} minutes</li>
                            <li><strong>Passing Score:</strong> {{ Math.round(quizDetails.question_count * 0.7) }}/{{ quizDetails.question_count }}</li>
                        </ul>
                    </div>
                    <div
                        style="background: #eafaf1; border-left: 4px solid #27ae60; padding: 18px 24px; border-radius: 8px;">
                        <h4 style="color: #27ae60; margin-bottom: 8px;">
                            <i class="fa-solid fa-stopwatch" style="margin-right: 8px;"></i>
                            Time Management Tips
                        </h4>
                        <ul style="padding-left: 18px; font-size: 16px;">
                            <li>Keep an eye on the timer displayed above.</li>
                            <li>Allocate your time wisely for each question.</li>
                            <li>Submit your answers before time runs out.</li>
                        </ul>
                    </div>
                    <div
                        style="background: #eaf2fb; border-left: 4px solid #2980b9; padding: 18px 24px; border-radius: 8px; margin-top: 18px;">
                        <h4 style="color: #2980b9; margin-bottom: 8px;">
                            <i class="fa-solid fa-tasks" style="margin-right: 8px;"></i>
                            Question Management Tips
                        </h4>
                        <ul style="padding-left: 18px; font-size: 16px;">
                            <li>If an answer is submitted, the question number in the Questions tab becomes <span
                                    style="color: green; font-weight: bold;">green</span>.</li>
                            <li>If a question is not visited, its number appears <span
                                    style="color: grey; font-weight: bold;">grey</span>.</li>
                            <li>If a question is unanswered but visited, its number appears <span
                                    style="color: red; font-weight: bold;">red</span>.</li>
                            <li>If a question is marked as viewed, its number appears <span
                                    style="color: blue; font-weight: bold;">blue</span>.</li>
                        </ul>
                        <div style="margin-top: 16px;">
                            <span
                                style="display: inline-block; margin-right: 12px; margin-bottom: 10px; font-size: 16px;">Example:</span><br />
                            <span
                                style="border-radius: 50%; border: 2px solid grey; box-shadow: 0 0 8px grey; width: 32px; height: 32px; display: inline-flex; align-items: center; justify-content: center; font-weight: bold; color: grey; margin-right: 8px;">1</span>
                            <span style="font-size: 14px; color: grey; margin-right: 18px;">Not Visited</span>
                            <span
                                style="border-radius: 50%; border: 2px solid green; box-shadow: 0 0 8px green; width: 32px; height: 32px; display: inline-flex; align-items: center; justify-content: center; font-weight: bold; color: green; margin-right: 8px;margin-bottom: 10px;">1</span>
                            <span style="font-size: 14px; color: green; margin-right: 18px;">Answered</span><br>
                            <span
                                style="border-radius: 50%; border: 2px solid red; box-shadow: 0 0 8px red; width: 32px; height: 32px; display: inline-flex; align-items: center; justify-content: center; font-weight: bold; color: red; margin-right: 8px;">1</span>
                            <span style="font-size: 14px; color: red; margin-right: 18px;">Unanswered</span>
                            <span
                                style="border-radius: 50%; border: 2px solid blue; box-shadow: 0 0 8px blue; width: 32px; height: 32px; display: inline-flex; align-items: center; justify-content: center; font-weight: bold; color: blue; margin-right: 8px;">1</span>
                            <span style="font-size: 14px; color: blue;">Marked as Viewed</span>
                        </div>

                    </div>
                </div>

            </div>
        </div>



        <div class="panel-footer">
            <div id="brn_1">
                <button class="btn btn-primary" @click="markAsViewed(currentQuestion)">Mark for Review</button>
                <div style="display: flex; gap: 10px;">
                    <button class="btn btn-warning" @click="saveAndNext">Save and Next</button>
                    <button class="btn btn-danger" @click="clearAnswer">Clear</button>
                </div>
            </div>
            <div id="brn_2">
                <button class="btn btn-info" v-if="activeTab" @click="closeTab()">Close</button>
                <button class="btn btn-success" @click="submitTest" :disabled="!canSubmit" :title="!canSubmit ? `Submit enabled after ${submitEnableTime} minutes` : ''">
                    Submit
                </button>
            </div>
        </div>
        
        <div v-if="violationMessage" class="violation-popup">
            <p>{{ violationMessage }}</p>
            <div class="violation-buttons">
                <button class="leave" @click="leaveTest">Leave Test</button>
                <button class="submit" @click="submitTest" :disabled="!canSubmit" :title="!canSubmit ? `Submit enabled after ${submitEnableTime} minutes` : ''">Submit Test</button>
                <button class="continue" @click="continueTest">Continue</button>
            </div>
        </div>
    </div>
</template>
<script>
import apiClient from '../api';
import router from '../router';
import logo from '../assets/logo.png';

export default {
    name: "QuizTaker",
    data() {
        return {
          
            quizDetails: {
                questions: [],
                subject: {},
            },
            currentQuestion: 1,
            activeTab: 'instruction',
            record: {},
            isTermination: false,

            // --- Answer and State Management ---
            answers: [],
            selectedAnswer: null,
            selectedAnswerArr: [],
            questionStates: [], // 'not-visited', 'unanswered', 'answered'
            markedForReview: [],
            securityHandlers: {},

            // --- Timers ---
            timeLeft: 0,
            timerInterval: null,
            questionTimes: [],
            questionStartTime: null,
            questionTimerInterval: null,
            
            // --- Security ---
            violationCount: 0,
            violationLimit: 15,
            violationMessage: null,
            securityInitialized: false,

            // --- Other ---
            canSubmit: false,
            submitEnableTime: 1,
            loading: false,
            logo: logo,
        };
    },
    computed: {
        answeredCount() {
            return this.questionStates.filter(state => state === 'answered').length;
        },
        unansweredCount() {
            return this.questionStates.filter(state => state === 'unanswered').length;
        },
        notVisitedCount() {
            return this.questionStates.filter(state => state === 'not-visited').length;
        },
        markedViewedCount() {
            return this.markedForReview.filter(marked => marked).length;
        },
        timeLeftDisplay() {
            return this.formatTime(this.timeLeft);
        },
        timeTakenDisplay() {
            const time = this.questionTimes[this.currentQuestion - 1] || 0;
            return this.formatTime(time);
        },
        timeUntilSubmitEnabled() {
            const totalDurationInMinutes = this.quizDetails.duration;
            const elapsedMinutes = Math.floor((totalDurationInMinutes * 60 - this.timeLeft) / 60);
            return Math.max(0, this.submitEnableTime - elapsedMinutes);
        },

    },
    methods: {
        // --- Initialization and Data Fetching ---
   
        async fetchQuestionDetails() {
            const quizId = this.$route.params.quizId;
            const username = this.$route.params.username;
            try {
                const response = await apiClient.get(`/quiz/user/${username}/quiz/${quizId}/questions`);
                this.quizDetails = response.data.quiz;
                const questionCount = this.quizDetails.question_count;

                this.answers = JSON.parse(localStorage.getItem(`quiz_answers_${quizId}_${username}`)) || Array(questionCount).fill(null);
                this.questionStates = JSON.parse(localStorage.getItem(`quiz_states_${quizId}_${username}`)) || Array(questionCount).fill('not-visited');
                this.markedForReview = JSON.parse(localStorage.getItem(`quiz_marked_${quizId}_${username}`)) || Array(questionCount).fill(false);
                this.questionTimes = JSON.parse(localStorage.getItem(`quiz_questionTimes_${quizId}_${username}`)) || Array(questionCount).fill(0);
                this.violationCount = parseInt(localStorage.getItem(`quiz_violationCount_${quizId}_${username}`), 10) || 0;

                const savedCurrent = parseInt(localStorage.getItem(`quiz_currentQuestion_${quizId}_${username}`), 10);
                this.currentQuestion = (savedCurrent > 0 && savedCurrent <= questionCount) ? savedCurrent : 1;

                const savedTimeLeft = parseInt(localStorage.getItem(`quiz_timeLeft_${quizId}_${username}`), 10);
                this.timeLeft = (savedTimeLeft > 0) ? savedTimeLeft : this.quizDetails.duration * 60;

                this.startTimer();
                this.goToQuestion(this.currentQuestion, true);
            } catch (error) {
                console.error("Error fetching quiz details:", error);
            }
        },

        // --- Question Navigation and State ---
        goToQuestion(questionNumber, isInitialLoad = false) {
            if (!isInitialLoad) {
                this.saveCurrentQuestionTime();
            }
            if (questionNumber < 1 || questionNumber > this.quizDetails.question_count) return;

            this.currentQuestion = questionNumber;
            localStorage.setItem(`quiz_currentQuestion_${this.$route.params.quizId}_${this.$route.params.username}`, questionNumber);

            if (this.questionStates[this.currentQuestion - 1] === 'not-visited') {
                this.questionStates[this.currentQuestion - 1] = 'unanswered';
                localStorage.setItem(`quiz_states_${this.$route.params.quizId}_${this.$route.params.username}`, JSON.stringify(this.questionStates));
            }
            this.loadAnswerForCurrentQuestion();
            this.startQuestionTimer();
        },

        loadAnswerForCurrentQuestion() {
            const questionIndex = this.currentQuestion - 1;
            const currentAnswer = this.answers[questionIndex];
            const questionType = this.quizDetails.questions[questionIndex]?.type;

            if (questionType === 'checkbox') {
                this.selectedAnswerArr = Array.isArray(currentAnswer) ? [...currentAnswer] : [];
                this.selectedAnswer = null;
            } else {
                this.selectedAnswer = currentAnswer;
                this.selectedAnswerArr = [];
            }
        },
        
        saveAndNext() {
            this.saveCurrentQuestionTime();
            const quizId = this.$route.params.quizId;
            const username = this.$route.params.username;
            const questionIndex = this.currentQuestion - 1;
            const questionType = this.quizDetails.questions[questionIndex].type;
            let answerIsEmpty = true;

            if (questionType === 'checkbox') {
                this.answers[questionIndex] = [...this.selectedAnswerArr];
                answerIsEmpty = this.selectedAnswerArr.length === 0;
            } else {
                this.answers[questionIndex] = this.selectedAnswer;
                answerIsEmpty = this.selectedAnswer === null || (typeof this.selectedAnswer === 'string' && this.selectedAnswer.trim() === '');
            }

            this.questionStates[questionIndex] = answerIsEmpty ? 'unanswered' : 'answered';

            localStorage.setItem(`quiz_answers_${quizId}_${username}`, JSON.stringify(this.answers));
            localStorage.setItem(`quiz_states_${quizId}_${username}`, JSON.stringify(this.questionStates));

            if (this.currentQuestion < this.quizDetails.question_count) {
                this.goToQuestion(this.currentQuestion + 1);
            } else {
                this.showViolationPopup('You have reached the end of the quiz. Please submit your answers.');
            }
        },
        
        clearAnswer() {
            const quizId = this.$route.params.quizId;
            const username = this.$route.params.username;
            const questionIndex = this.currentQuestion - 1;
            const questionType = this.quizDetails.questions[questionIndex].type;

            if (questionType === 'checkbox') {
                this.selectedAnswerArr = [];
            } else {
                this.selectedAnswer = null;
            }
            this.answers[questionIndex] = null;
            this.questionStates[questionIndex] = 'unanswered';

            localStorage.setItem(`quiz_answers_${quizId}_${username}`, JSON.stringify(this.answers));
            localStorage.setItem(`quiz_states_${quizId}_${username}`, JSON.stringify(this.questionStates));
        },

        markAsViewed(questionNumber) {
            const quizId = this.$route.params.quizId;
            const username = this.$route.params.username;
            const questionIndex = questionNumber - 1;
            this.markedForReview[questionIndex] = !this.markedForReview[questionIndex];

            if (this.questionStates[questionIndex] === 'not-visited') {
                this.questionStates[questionIndex] = 'unanswered';
                localStorage.setItem(`quiz_states_${quizId}_${username}`, JSON.stringify(this.questionStates));
            }
            localStorage.setItem(`quiz_marked_${quizId}_${username}`, JSON.stringify(this.markedForReview));
        },

        getQuestionButtonStyle(n) {
            const state = this.questionStates[n - 1];
            const isMarked = this.markedForReview[n - 1];
            const isCurrent = this.currentQuestion === n;

            let bgColor = '#fff'; // Default for 'not-visited'
            let fgColor = 'grey';
            let borderColor = 'grey';

            if (state === 'answered') {
                bgColor = 'green'; fgColor = '#fff'; borderColor = 'green';
            } else if (state === 'unanswered') {
                bgColor = 'red'; fgColor = '#fff'; borderColor = 'red';
            }

            if (isMarked) {
                bgColor = 'blue'; fgColor = '#fff'; borderColor = 'blue';
            }

            if (isCurrent) {
                bgColor = '#f39c12'; fgColor = '#fff'; borderColor = '#e67e22';
            }

            return {
                background: bgColor,
                color: fgColor,
                border: `2px solid ${borderColor}`,
                borderRadius: '50%',
                width: '36px',
                height: '36px',
                fontWeight: 'bold',
                cursor: 'pointer',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                transition: 'all 0.2s ease-in-out',
                boxShadow: isCurrent ? '0 0 10px rgba(0,0,0,0.4)' : 'none',
                transform: isCurrent ? 'scale(1.1)' : 'scale(1)'
            };
        },


        // --- Timer Methods ---
        startTimer() {
            if (this.timerInterval) return;
            if (this.quizDetails.duration && this.timeLeft > 0) {
                const totalDurationInSeconds = this.quizDetails.duration * 60;
                const enableAfterSeconds = this.submitEnableTime * 60;
                this.timerInterval = setInterval(() => {
                    if (this.timeLeft > 0) {
                        this.timeLeft--;
                        localStorage.setItem(`quiz_timeLeft_${this.$route.params.quizId}_${this.$route.params.username}`, this.timeLeft);
                        if (this.timeLeft <= totalDurationInSeconds - enableAfterSeconds) {
                            this.canSubmit = true;
                    }
                    } else {
                        this.stopTimer();
                        alert("Time's up!");
                        this.submitTest();
                    }
                }, 1000);
            }
        },
        stopTimer() {
            if (this.timerInterval) {
                clearInterval(this.timerInterval);
                this.timerInterval = null;
            }
        },
        formatTime(seconds) {
            const min = Math.floor(seconds / 60);
            const sec = seconds % 60;
            return `${min}m ${sec < 10 ? '0' : ''}${sec}s`;
        },
        startQuestionTimer() {
            this.stopQuestionTimer();
            this.questionStartTime = Date.now();
            this.questionTimerInterval = setInterval(() => {
                const idx = this.currentQuestion - 1;
                if (this.questionTimes[idx] !== undefined) {
                    this.questionTimes[idx]++;
                }
            }, 1000);
        },
        stopQuestionTimer() {
            if (this.questionTimerInterval) {
                clearInterval(this.questionTimerInterval);
                this.questionTimerInterval = null;
            }
        },
        saveCurrentQuestionTime() {
            if (this.questionStartTime) {
                // const idx = this.currentQuestion - 1;
                // const elapsed = Math.floor((Date.now() - this.questionStartTime) / 1000);
                // this.questionTimes[idx] = (this.questionTimes[idx] || 0) + elapsed;
                localStorage.setItem(`quiz_questionTimes_${this.$route.params.quizId}_${this.$route.params.username}`, JSON.stringify(this.questionTimes));
                this.questionStartTime = null;
            }
            this.stopQuestionTimer();
        },

        // --- UI and Security Methods ---
        openTab(tabName) {
            this.activeTab = tabName;
            document.getElementById('panel_1').style.width = '70%';
            document.getElementById('panel_2').style.width = '30%';
        },
        closeTab() {
            this.activeTab = '';
            document.getElementById('panel_1').style.width = '100%';
            document.getElementById('panel_2').style.width = '0%';
        },
        startTest() {
            this.requestFullscreen();
            this.securityInitialized = true;
            this.fetchQuestionDetails();
        },
        requestFullscreen() {
            const el = document.documentElement;
            if (el.requestFullscreen) el.requestFullscreen().catch(err => console.log(err));
        },
        showViolationPopup(message) {
            this.violationMessage = "⚠️ " + message;
            
            this.stopQuestionTimer();
            this.saveCurrentQuestionTime();
        },
        handleViolation(reason) {
            if (this.isTermination) return; // Prevent multiple violations from triggering termination
            this.violationCount++;
            localStorage.setItem(`quiz_violationCount_${this.$route.params.quizId}_${this.$route.params.username}`, this.violationCount);
            console.warn("Violation:", reason);
            this.showViolationPopup(reason);
            if (this.violationCount >= this.violationLimit) {
                this.isTermination = true;
                this.violationMessage = null;
                setInterval(() => {
                    document.body.innerHTML = "<h1 style='color:red;text-align:center;margin-top:50vh'>Test terminated due to repeated security violations.</h1>";
                }, 5000);
                
                this.submitTest();
            }
        },
        continueTest() {
            this.violationMessage = null;
            this.requestFullscreen();
            this.startTimer();
            this.startQuestionTimer();
        },
        leaveTest() {
            router.push({
                name: 'QuizCollection',
                params: { username: this.$route.params.username }
            });
            localStorage.removeItem(`quiz_answers_${quizId}_${username}`);
            localStorage.removeItem(`quiz_states_${quizId}_${username}`);
            localStorage.removeItem(`quiz_marked_${quizId}_${username}`);
            localStorage.removeItem(`quiz_questionTimes_${quizId}_${username}`);
            localStorage.removeItem(`quiz_currentQuestion_${quizId}_${username}`);
            localStorage.removeItem(`quiz_timeLeft_${quizId}_${username}`);
            localStorage.removeItem(`quiz_violationCount_${quizId}_${username}`);
        },
        checkAnswer(userAnswer, question) {
            if (userAnswer === null || userAnswer === undefined) return false;
            const { type, correct_answer, correct_options } = question;

            if (type === 'text') {
                return userAnswer.trim().toLowerCase() === correct_answer.trim().toLowerCase();
            }
            if (type === 'radio') {
                // API correct_options is "OptionC", userAnswer is "C".
                const correctAnswerLabel = correct_options.replace('Option', '');
                return userAnswer === correctAnswerLabel;
            }
            if (type === 'checkbox') {
                // API correct_options is "OptionA,OptionB,..."
                const correctAnswerLabels = correct_options.split(',').map(opt => opt.trim().replace('Option', ''));
                if (!Array.isArray(userAnswer) || userAnswer.length !== correctAnswerLabels.length) {
                    return false;
                }
                const sortedUserAnswer = [...userAnswer].sort().join(',');
                const sortedCorrectAnswer = [...correctAnswerLabels].sort().join(',');
                return sortedUserAnswer === sortedCorrectAnswer;
            }
            return false;
        },
        async submitTest() {
        
            this.stopTimer();
            this.stopQuestionTimer();
            this.saveCurrentQuestionTime();

            let summary = {
                correct: 0,
                incorrect: 0,
                skipped: 0,
                total_questions: this.quizDetails.question_count,
                total_time_taken: (this.quizDetails.duration * 60) - this.timeLeft,
                total_score: 0,
                max_score: this.quizDetails.question_count * 10,
                Date: new Date().toISOString(),
            };

            let results = [];

            for (let i = 0; i < this.quizDetails.question_count; i++) {
                const question = this.quizDetails.questions[i];
                const userAnswer = this.answers[i];
                const isSkipped = userAnswer === null || (Array.isArray(userAnswer) && userAnswer.length === 0) || (typeof userAnswer === 'string' && userAnswer.trim() === '');
                const isCorrect = !isSkipped && this.checkAnswer(userAnswer, question);

                let status = 'Skipped';
                if (!isSkipped) {
                    status = isCorrect ? 'Correct' : 'Incorrect';
                }

                if (status === 'Correct') summary.correct++;
                else if (status === 'Incorrect') summary.incorrect++;
                else summary.skipped++;

                let correctAnswerForRecord;
                if (question.type === 'text') {
                    correctAnswerForRecord = question.correct_answer;
                } else {
                    correctAnswerForRecord = question.correct_options;
                }

                results.push({
                    question: question.text,
                    question_type: question.type,
                    your_answer: userAnswer,
                    correct_answer: correctAnswerForRecord,
                    status: status,
                    time_taken: this.questionTimes[i] || 0,
                    score: isCorrect ? 10 : 0,
                });
            }
            
            summary.total_score = summary.correct * 10;
            summary.accuracy = summary.total_questions > 0 ? (summary.correct / summary.total_questions) * 100 : 0;

            this.record = {
                user_id: this.$route.params.username,
                quizId: this.$route.params.quizId,
                results: results,
                summary: summary,
            };

            console.log("Final Record:", JSON.stringify(this.record, null, 2));

            try {
                await apiClient.post(`/quiz/user/${this.$route.params.username}/quiz/${this.$route.params.quizId}/submit`, this.record, {
                    withCredentials: true,
                });

                this.loading = true;

                const quizId = this.$route.params.quizId;
                localStorage.removeItem(`quiz_answers_${quizId}_${this.$route.params.username}`);
                localStorage.removeItem(`quiz_states_${quizId}_${this.$route.params.username}`);
                localStorage.removeItem(`quiz_marked_${quizId}_${this.$route.params.username}`);
                localStorage.removeItem(`quiz_questionTimes_${quizId}_${this.$route.params.username}`);
                localStorage.removeItem(`quiz_currentQuestion_${quizId}_${this.$route.params.username}`);
                localStorage.removeItem(`quiz_timeLeft_${quizId}_${this.$route.params.username}`);
                localStorage.removeItem(`quiz_violationCount_${quizId}_${this.$route.params.username}`);

                setTimeout(() => {
                    this.loading = false;
                    this.$router.push({
                        name: 'Success'
                    });
                }, 10000);
          

            } catch (error) {
                console.error("Error submitting test results:", error);
                alert("There was an error submitting your test. Please try again.");
                this.startTimer();
            }
        },
    
    
    // --- Security and Violation Handling ---
   
       addSecurityListeners() {
            // Define handlers and store their references
            this.securityHandlers = {
                onFullscreenChange: () => {
                    if (!document.fullscreenElement) this.handleViolation("Exited fullscreen");
                },
                onVisibilityChange: () => {
                    if (document.hidden) this.handleViolation("Tab switch detected");
                },
                onBlur: () => {
                    this.handleViolation("Window unfocused");
                },
                onBeforeUnload: (e) => {
                    e.preventDefault();
                    e.returnValue = "";
                    this.handleViolation("Page reload/close attempt");
                },
                onContextMenu: e => e.preventDefault(),
                onCopy: e => e.preventDefault(),
                onPaste: e => e.preventDefault(),
                onCut: e => e.preventDefault(),
                onDragStart: e => e.preventDefault(),
                onSelectStart: e => e.preventDefault(),
                onKeyDown: (e) => {
                    if ((e.ctrlKey || e.metaKey) && ['c', 'v', 'x', 'a', 'r'].includes(e.key.toLowerCase())) {
                        e.preventDefault();
                        this.handleViolation("Shortcut Ctrl+" + e.key.toUpperCase());
                    }
                    if (e.key === "PrintScreen" || e.key === 'F5') {
                        e.preventDefault();
                        this.handleViolation("Disallowed key pressed: " + e.key);
                    }
                },
                onPopState: () => {
                    this.handleViolation("Back/Forward navigation attempt");
                    alert("You cannot navigate back or forward during the test.");
                    window.history.pushState(null, document.title, window.location.href);
                }
            };

            // Add listeners using the stored handlers
            Object.keys(this.securityHandlers).forEach(key => {
                const eventMap = {
                    onFullscreenChange: { target: document, event: 'fullscreenchange' },
                    onVisibilityChange: { target: document, event: 'visibilitychange' },
                    onBlur: { target: window, event: 'blur' },
                    onBeforeUnload: { target: window, event: 'beforeunload' },
                    onContextMenu: { target: document, event: 'contextmenu' },
                    onCopy: { target: document, event: 'copy' },
                    onPaste: { target: document, event: 'paste' },
                    onCut: { target: document, event: 'cut' },
                    onDragStart: { target: document, event: 'dragstart' },
                    onSelectStart: { target: document, event: 'selectstart' },
                    onKeyDown: { target: document, event: 'keydown' },
                    onPopState: { target: window, event: 'popstate' }
                };
                if(eventMap[key]) {
                    eventMap[key].target.addEventListener(eventMap[key].event, this.securityHandlers[key]);
                }
            });
        },

     
        removeSecurityListeners() {
            // Remove listeners using the exact same handler references
            Object.keys(this.securityHandlers).forEach(key => {
                 const eventMap = {
                    onFullscreenChange: { target: document, event: 'fullscreenchange' },
                    onVisibilityChange: { target: document, event: 'visibilitychange' },
                    onBlur: { target: window, event: 'blur' },
                    onBeforeUnload: { target: window, event: 'beforeunload' },
                    onContextMenu: { target: document, event: 'contextmenu' },
                    onCopy: { target: document, event: 'copy' },
                    onPaste: { target: document, event: 'paste' },
                    onCut: { target: document, event: 'cut' },
                    onDragStart: { target: document, event: 'dragstart' },
                    onSelectStart: { target: document, event: 'selectstart' },
                    onKeyDown: { target: document, event: 'keydown' },
                    onPopState: { target: window, event: 'popstate' }
                };
                if(eventMap[key]) {
                    eventMap[key].target.removeEventListener(eventMap[key].event, this.securityHandlers[key]);
                }
            });

            // Clear the interval for dev tools detection
            if (this.devtoolsInterval) {
                clearInterval(this.devtoolsInterval);
                this.devtoolsInterval = null;
            }
        },
        // Add this method within your 'methods' object
exitFullscreen() {
    if (document.fullscreenElement) {
        document.exitFullscreen().catch(err => console.error(err));
    }
},
        
        detectDevTools() {
            // Store the interval ID so it can be cleared later
            this.devtoolsInterval = setInterval(() => {
                const threshold = 160;
                if (
                    window.outerWidth - window.innerWidth > threshold ||
                    window.outerHeight - window.innerHeight > threshold
                ) {
                    this.handleViolation("Developer Tools Opened");
                    // Terminate and clean up immediately
                    document.body.innerHTML = "<h1 style='color:red;text-align:center;margin-top:50vh'>Test terminated due to security violation.</h1>";
                    this.removeSecurityListeners();
                    this.leaveTest(); // Redirect to leave the test
                   // Stop further checks
                }
            }, 1000);
        },
    },
    mounted() {
        
        this.startTest();
        this.detectDevTools();
        this.addSecurityListeners();
        const quizId = this.$route.params.quizId;
        const savedTimeLeft = parseInt(localStorage.getItem(`quiz_timeLeft_${quizId}_${this.$route.params.username}`), 10);
        if (savedTimeLeft && savedTimeLeft > 0 && this.quizDetails.duration) {
            this.timeLeft = savedTimeLeft;
        }
        // Restore violationCount
        const savedViolationCount = parseInt(localStorage.getItem(`quiz_violationCount_${quizId}_${this.$route.params.username}`), 10);
        if (savedViolationCount && savedViolationCount > 0) {
            this.violationCount = savedViolationCount;
        }

    },
    beforeUnmount() {
        this.saveCurrentQuestionTime();
        this.stopTimer();
        this.stopQuestionTimer();
        this.removeSecurityListeners();
        this.exitFullscreen();
        // Remove devtools detection
        clearInterval(this.devtoolsInterval);
        this.devtoolsInterval = null;

        // Clear local storage for this quiz
        const quizId = this.$route.params.quizId;
        localStorage.removeItem(`quiz_answers_${quizId}_${this.$route.params.username}`);
        localStorage.removeItem(`quiz_states_${quizId}_${this.$route.params.username}`);
        localStorage.removeItem(`quiz_timeLeft_${quizId}_${this.$route.params.username}`);
        localStorage.removeItem(`quiz_violationCount_${quizId}_${this.$route.params.username}`);
        localStorage.removeItem(`quiz_marked_${quizId}_${this.$route.params.username}`);
        localStorage.removeItem(`quiz_questionTimes_${quizId}_${this.$route.params.username}`);
        localStorage.removeItem(`quiz_currentQuestion_${quizId}_${this.$route.params.username}`);
        
    }
};
</script>


<style>
.violation-popup {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    background: rgba(235, 216, 217, 0.95);
    color: white;
    padding: 24px;
    border-radius: 12px;
    z-index: 10000;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    text-align: center;
    max-width: 400px;
    width: 90%;
}

.violation-popup p {
    margin-bottom: 16px;
    font-size: 18px;
}

.violation-buttons {
    display: flex;
    gap: 12px;
    justify-content: center;
}

.violation-buttons button {
    padding: 8px 16px;
    font-weight: bold;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    transition: background 0.3s;
}

button.leave {
    background-color: #dc3545;
    color: white;
}

button.leave:hover {
    background-color: #c82333;
}

button.submit {
    background-color: #ffc107;
    color: black;
}

button.submit:hover {
    background-color: #e0a800;
}

button.continue {
    background-color: #28a745;
    color: white;
}

button.continue:hover {
    background-color: #218838;
}

.quizContainer {
    width: 100%;
    height: 100vh;
    display: flex;
    flex-direction: column;
    background-color: #f8f9fa;
}

.panel-footer {
    display: flex;
    justify-content: space-between;
    padding: 10px;
    background-color: #f8f9fa;
    border-top: 1px solid #dee2e6;
}

#brn_1 {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 70%;
    margin-right: 20px;
}

table {
    width: 100%;
    text-align: center;
}

#brn_2 {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    width: 30%;
    margin-right: 20px;
    gap: 180px;
}

#section_1 {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 20px;
    background-color: #f8f9fa;
    border-bottom: 1px solid #dee2e6;
}
.form-check:hover {
    background-color: #e9ecef;
}
.form-check.checked{
    background-color: #ffeeba;
    border-color: #ffc107;
}

#section_2 {
    display: flex;
    justify-content: space-between;
    padding: 20px;
    align-items: center;
    padding-bottom: 0px;
    background-color: #ffffff;
    border-bottom: 1px solid #dee2e6;
}

#intro {
    display: flex;
    align-items: start;
    gap: 10px;
    font-size: 14px;
}

.panel-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background-color: #f1f1f1;
    border-bottom: 1px solid #dee2e6;
}

.panel-header_1 {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 70%;
    padding: 10px;
    padding-right: 22px;
    padding-bottom: 0px;
    border-right: 1px solid #dee2e6;

}

.panel-header_2 {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 30%;
    padding: 10px;
    padding-bottom: 0px;

}

.panel-header h6 {
    padding: 4px;
    cursor: pointer;

}

.panel-header h6:hover {
    background-color: #93aecb;
    border-radius: 5px;
}

.panel-body {
    padding: 20px;
    background-color: #ffffff;
}

#ques_area {
    padding: 20px;
    font-size: 26px;
}

#ans_area {
    padding: 20px;
    font-size: 18px;
    border-top: 1px solid #dee2e6;
}

#option_text_area_selector {
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 10px;
}

#option_text_area_selector .form-check {
    margin-bottom: 10px;
    padding: 10px;
    border: 1px solid #dee2e6;
    border-radius: 5px;
    background-color: #f8f9fa;
    display: flex;
    align-items: center;
    gap: 10px;

}
.form-check.checked {
    background-color: #ffeeba;
    border-color: #ffc107;
}
.loading-container {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background: url("@/assets/187995640_m_normal_none-scaled.jpg");
  background-size: cover;
  overflow: hidden;
}


#page {
  display: flex;
  justify-content: center;
  align-items: center;
}

#containr {
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
}
#limi img{
  width: 100px;
  height: 100px;
  border-radius: 50%;
}


#ring {
  width: 190px;
  height: 190px;
  border: 1px solid transparent;
  border-radius: 50%;
  position: absolute;
}

#ring:nth-child(1) {
  border-bottom: 8px solid rgb(240, 42, 230);
  animation: rotate1 2s linear infinite;
}

@keyframes rotate1 {
  from {
    transform: rotateX(50deg) rotateZ(110deg);
  }

  to {
    transform: rotateX(50deg) rotateZ(470deg);
  }
}

#ring:nth-child(2) {
  border-bottom: 8px solid rgb(240, 19, 67);
  animation: rotate2 2s linear infinite;
}

@keyframes rotate2 {
  from {
    transform: rotateX(20deg) rotateY(50deg) rotateZ(20deg);
  }

  to {
    transform: rotateX(20deg) rotateY(50deg) rotateZ(380deg);
  }
}

#ring:nth-child(3) {
  border-bottom: 8px solid rgb(3, 170, 170);
  animation: rotate3 2s linear infinite;
}

@keyframes rotate3 {
  from {
    transform: rotateX(40deg) rotateY(130deg) rotateZ(450deg);
  }

  to {
    transform: rotateX(40deg) rotateY(130deg) rotateZ(90deg);
  }
}

#ring:nth-child(4) {
  border-bottom: 8px solid rgb(207, 135, 1);
  animation: rotate4 2s linear infinite;
}

@keyframes rotate4 {
  from {
    transform: rotateX(70deg) rotateZ(270deg);
  }

  to {
    transform: rotateX(70deg) rotateZ(630deg);
  }
}

.panel {
    display: flex;
    flex-direction: row;
    width: 100%;


}

#panel_1 {
    width: 70%;
    max-height: 70vh;
    overflow-y: auto;
    border-right: 1px solid #dee2e6;
    scrollbar-width: none;
    /* Firefox */
}

#panel_1::-webkit-scrollbar {
    display: none;
    /* Chrome, Safari */
}

#panel_2 {
    width: 30%;
    max-height: 70vh;
    overflow-y: auto;
    background-color: #f8f9fa;
    scrollbar-width: none;
    /* Firefox */
}

#panel_2::-webkit-scrollbar {
    display: none;
    /* Chrome, Safari */
}
</style>
