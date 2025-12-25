<template>
    <div class="ques-setup">
        <div id="card" style="justify-content: center; display: block;">
            <div id="row">
                <div id="data">
                    <h4><i class="fa-solid fa-book"></i> {{ quiz.quiz_name }} | {{ chapter.chapter_name }}</h4>
                </div>
                <div id="data">
                    <h4><i class="fa-solid fa-graduation-cap"></i> {{ subject.subject_name }} | {{ subject.subject_level
                        }}</h4>
                </div>
                <div id="data">
                    <h4><i class="fa-solid fa-circle-info"></i> {{ quiz.total_question }} Questions</h4>
                </div>
            </div>
            <p>{{ quiz.quiz_description }}</p>
        </div>

        <div id="card">
            <table>
                <thead>
                    <tr>
                        <th>Question ID</th>
                        <th>Question Description</th>
                        <th>Answer Type</th>
                        <th>Correct Option</th>
                        <th>Difficulty Level</th>
                        <th>Answer</th>
                        <th colspan="2">Action</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="question in questions" :key="question.question_id">
                        <td>{{ question.question_id }}</td>
                        <td>{{ question.description }}</td>
                        <td>{{ question.answer_type }}</td>
                        <td>
                            <span v-if="question.answer_type === 'radio'">
                                {{ formatCorrectOption(question.correct_options) }}
                            </span>
                            <span v-else-if="question.answer_type === 'checkbox'">
                                {{ question.correct_options.join(', ') }}
                            </span>
                            <span v-else>N/A</span>
                        </td>
                        <td>{{ question.difficulty }}</td>
                        <td v-if="question.answer_type === 'text'">
                            {{ question.correct_answer || "N/A" }}
                        </td>
                        <td v-else-if="question.answer_type === 'radio'">
                            {{ getCorrectOptionLabel(question.correct_options[0], question.options) }}
                        </td>
                        <td v-else-if="question.answer_type === 'checkbox'">
                            {{question.correct_options.map(option => getCorrectOptionLabel(option.trim(),
                                question.options)).join(", ")}}
                        </td>
                        <td v-else>N/A</td>
                        <td><button class="btn btn-light" @click="openQuestionSetup(true, question)"><i
                                    class="fa-solid fa-edit"></i> Edit</button></td>
                        <td><button class="btn btn-danger" @click="deleteQuestion(question.question_id)"><i
                                    class="fa-solid fa-trash"></i> Delete</button></td>
                    </tr>
                </tbody>
            </table>
        </div>

        <button class="bten" @click="openQuestionSetup(false)"><i class="fa-solid fa-add"></i> Add Question</button>

        <div id="card" class="pop-out" v-if="questionSetup">
            <form @submit.prevent="saveQuestion">
                <h3 style="text-align: center;">{{ isEditing ? 'Edit Question' : 'Add Question' }}</h3>

                <div id="row">
                    <div id="data">
                        <label for="answertype">Answer Type</label>
                        <select v-model="form.answertype">
                            <option value="none">Select Answer Type</option>
                            <option value="radio">Radio</option>
                            <option value="text">Text</option>
                            <option value="checkbox">Checkbox</option>
                        </select>
                    </div>
                    <div id="data">
                        <label for="difficulty-level">Difficulty Level</label>
                        <select v-model="form.difficultylevel">
                            <option value="none">Select Difficulty Level</option>
                            <option value="easy">Easy</option>
                            <option value="medium">Medium</option>
                            <option value="hard">Hard</option>
                        </select>
                    </div>
                </div>

                <div id="data">
                    <label for="QuestionDescription">Question Description</label>
                    <textarea v-model="form.QuestionDescription" rows="5"
                        placeholder="Enter Question Description"></textarea>
                </div>

                <div id="row" v-if="showOptions" style="flex-wrap: wrap;">
                    <div id="data">
                        <label for="OptionA">Option A</label>
                        <input type="text" v-model="form.OptionA">
                    </div>
                    <div id="data">
                        <label for="OptionB">Option B</label>
                        <input type="text" v-model="form.OptionB">
                    </div>
                    <div id="data">
                        <label for="OptionC">Option C</label>
                        <input type="text" v-model="form.OptionC">
                    </div>
                    <div id="data">
                        <label for="OptionD">Option D</label>
                        <input type="text" v-model="form.OptionD">
                    </div>
                </div>

                <div id="data" v-if="form.answertype === 'radio'">
                    <label for="CorrectOption">Correct Option</label>
                    <select v-model="form.CorrectOption">
                        <option value="none">Select Correct Option</option>
                        <option value="OptionA">Option A</option>
                        <option value="OptionB">Option B</option>
                        <option value="OptionC">Option C</option>
                        <option value="OptionD">Option D</option>
                    </select>
                </div>

                <div id="data" v-if="form.answertype === 'text'">
                    <label for="CorrectAnswer">Correct Answer</label>
                    <input type="text" v-model="form.CorrectAnswer">
                </div>

                <div id="data" v-if="form.answertype === 'checkbox'" style="flex-wrap: wrap;">
                    <label>Correct Checkboxes</label>
                    <div id="row">
                        <label><input type="checkbox" v-model="form.checkBoxA"> Option A</label>
                        <label><input type="checkbox" v-model="form.checkBoxB"> Option B</label>
                        <label><input type="checkbox" v-model="form.checkBoxC"> Option C</label>
                        <label><input type="checkbox" v-model="form.checkBoxD"> Option D</label>
                    </div>
                </div>

                <div id="row">
                    <button class="btn btn-success" type="submit">Save</button>
                    <button class="btn btn-danger" @click="closeQuestionSetup">Cancel</button>
                </div>
            </form>
        </div>
    </div>
</template>

<script>
import apiClient from '../api';

export default {
    data() {
        return {
            questionSetup: false,
            isEditing: false,
            chapter: {},
            quiz: {},
            subject: {},
            questions: [],
            form: this.getEmptyForm(),
           
        };
    },
    watch: {
        'form.answertype': function (newType, oldType) {
            if (newType !== oldType) {
                // Reset fields based on the new answer type
                if (newType === 'text') {
                    this.form.CorrectAnswer = '';
                    this.form.OptionA = '';
                    this.form.OptionB = '';
                    this.form.OptionC = '';
                    this.form.OptionD = '';
                    this.form.CorrectOption = 'none';
                    this.form.checkBoxA = false;
                    this.form.checkBoxB = false;
                    this.form.checkBoxC = false;
                    this.form.checkBoxD = false;
                } else if (newType === 'radio') {
                    this.form.CorrectAnswer = '';
                    this.form.CorrectOption = 'none';
                    this.form.checkBoxA = false;
                    this.form.checkBoxB = false;
                    this.form.checkBoxC = false;
                    this.form.checkBoxD = false;
                } else if (newType === 'checkbox') {
                    this.form.CorrectAnswer = '';
                    this.form.CorrectOption = 'none';
                }
            }
        }
    },
    computed: {
        showOptions() {
            return this.form.answertype === "radio" || this.form.answertype === "checkbox";
        },
    },
    methods: {
        getCorrectOptionLabel(correctOption, options) {
            const optionMap = {
                "OptionA": options[0] || "Option A",
                "OptionB": options[1] || "Option B",
                "OptionC": options[2] || "Option C",
                "OptionD": options[3] || "Option D"
            };
            return optionMap[correctOption] || correctOption;
        },
        async fetchData() {
            try {
                const { quizId } = this.$route.params;
                const response = await apiClient.get(`/admin/Dashboard/${quizId}/Question`);
                this.quiz = response.data.quiz;
                this.chapter = response.data.chapter;
                this.subject = response.data.subject;
                this.questions = response.data.questions;
            } catch (error) {
                console.error("Error fetching data:", error);
            }
        },
        openQuestionSetup(editing = false, question = null) {
            this.questionSetup = true;
            this.isEditing = editing;
            if (editing && question) {
                this.form = {
                    question_id: question.question_id || "",
                    answertype: question.answer_type || "none",
                    difficultylevel: question.difficulty || "none",
                    QuestionDescription: question.description || "",
                    OptionA: question.options[0] || "",
                    OptionB: question.options[1] || "",
                    OptionC: question.options[2] || "",
                    OptionD: question.options[3] || "",
                    CorrectAnswer: question.answer_type === "text" ? question.correct_answer || "" : "",
                    CorrectOption: question.answer_type === "radio" ? question.correct_options[0] || "none" : "none",
                    checkBoxA: question.answer_type === "checkbox" ? question.correct_options.map(opt => opt.trim()).includes("OptionA") : false,
                    checkBoxB: question.answer_type === "checkbox" ? question.correct_options.map(opt => opt.trim()).includes("OptionB") : false,
                    checkBoxC: question.answer_type === "checkbox" ? question.correct_options.map(opt => opt.trim()).includes("OptionC") : false,
                    checkBoxD: question.answer_type === "checkbox" ? question.correct_options.map(opt => opt.trim()).includes("OptionD") : false,

                };
            } else {
                this.form = this.getEmptyForm();
            }
        },
        closeQuestionSetup() {
            this.questionSetup = false;
        },
        formatCorrectOption(correctOptions) {
            return correctOptions.length ? correctOptions.join(', ') : "N/A";
        },
        getEmptyForm() {
            return { answertype: "none", difficultylevel: "none", QuestionDescription: "", CorrectOption: "none", CorrectAnswer: "", checkBoxA: false, checkBoxB: false, checkBoxC: false, checkBoxD: false };
        },
        async deleteQuestion(questionId) {
            if (confirm("Are you sure you want to delete this Question?")) {
                try {
                    await apiClient.delete(`/admin/Dashboard/${this.quiz.quiz_id}/Question/${questionId}`, {
                      
                        withCredentials: true, // Important if Flask stores CSRF token in cookies
                    });

                    this.fetchData(); // Refresh the data after successful deletion
                } catch (error) {
                    console.error("Error deleting question:", error);
                    alert("Failed to delete the question. Please try again.");
                }
            }
        },
        async saveQuestion() {
            try {
                const endpoint = this.isEditing
                    ? `/admin/Dashboard/${this.quiz.quiz_id}/Question/${this.form.question_id}`
                    : `/admin/Dashboard/${this.quiz.quiz_id}/Question`;

                const method = this.isEditing ? "put" : "post";

                await apiClient[method](endpoint, this.form, {
                   
                    withCredentials: true, // Important if Flask stores CSRF token in cookies
                });

                this.fetchData(); // Refresh the data after saving
                this.closeQuestionSetup(); // Close the form
            } catch (error) {
                console.error("Error saving question:", error);
                alert("Failed to save the question. Please try again.");
            }
        },

    },
    mounted() {
        this.fetchData();
    },
};
</script>




<style scoped>
table i:hover {
    cursor: pointer;
    color: rgb(242, 18, 18);
}

.bten {
    padding: 10px;
    width: 200px;
    border-radius: 5px;
    border: 1px solid green;
    background: green;
    float: right;
    color: white;
    text-align: center;
    margin: 10px;
    cursor: pointer;
}

i {
    margin-left: 10px;
    margin-right: 10px;
}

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

.pop-out {
    position: absolute;
    top: 50%;
    left: 60%;
    transform: translate(-50%, -50%);
    background: white;
    padding: 20px;
    border-radius: 10px;
    max-height: 500px;
    overflow: auto;
    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
    z-index: 100;
    max-width: 900px;
}

#data,
#cata {
    display: flex;
    flex-direction: column;
    margin: 10px;
}

#data label,
#cata label {
    margin: 5px;
    font-weight: bold;
}

#data select,
#cata select {
    margin: 5px;
    padding: 5px;
    border-radius: 5px;
    border: 1px solid green;
    width: 300px;
    padding: 10px;
}

#data textarea {
    margin: 5px;
    padding: 5px;
    border-radius: 5px;
    border: 1px solid green;
}

#data input {
    margin: 5px;
    padding: 10px;
    border-radius: 5px;

    border: 1px solid green;
}

#row {
    display: flex;
    align-items: center;
    padding: 10px;
    justify-content: space-around;
    margin: 10px;
}

#card {
    padding: 20px;
    background: #f1f2f6;
    border-radius: 15px;
    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
    display: flex;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
    margin-bottom: 20px;
}


#card p {
    font-size: 1rem;
    color: #636e72;
    margin: 10px;
}
</style>