<template>
    <div id="chapter-setup">
        <div id="card" style="justify-content: center; display: block;">
            <div id="row">
                <div id="data">
                    <h4><i class="fa-solid fa-book"></i>{{ chapter.chapter_name }}</h4>
                </div>
                <div id="data">
                    <h4><i class="fa-solid fa-graduation-cap"></i>Class {{ subject.subject_level }} | {{
                        subject.subject_name }}</h4>
                </div>
                <div id="data">
                    <h4><i class="fa-solid fa-circle-info"></i>{{ quizzes.length }} Quizzes</h4>
                </div>
            </div>
            <p>{{ chapter.chapter_description }}</p>
        </div>

        <div id="card">
            <table>
                <thead>
                    <tr>
                        <th>Quiz ID</th>
                        <th>Quiz Name</th>
                        <th>Total Question</th>
                        <th>Chapter ID</th>
                        <th>Duration</th>
                        <th>Premium | price</th>

                        <th colspan="4">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="quiz in quizzes" :key="quiz.quiz_id">
                        <td>{{ quiz.quiz_id }}</td>
                        <td>{{ quiz.quiz_name }}</td>
                        <td>{{ quiz.total_questions }}</td>
                        <td>{{ quiz.chapter_id }}</td>
                        <td>{{ quiz.duration }} Min's</td>
                        <td>{{ quiz.premium }} | {{ quiz.price }}</td>
                        <td>
                            <button class="btn btn-light" @click="editQuiz(quiz)">
                                <i class="fa-solid fa-edit" style="margin-right: 4px;"></i>Edit
                            </button>
                        </td>
                        <td>
                            <button class="btn btn-primary"
                                @click="$router.push(`/admin-panel/Dashboard/${quiz.quiz_id}/Question`)">
                                <i class="fa-solid fa-add" style="margin-right: 4px;margin-left: 0px;"></i>Questions
                            </button>
                        </td>
                        <td>
                            <button class="btn btn-info" @click="publishQuiz(quiz.quiz_id)">
                                <i class="fa-solid fa-eye" style="margin-right: 4px"></i>{{ quiz.status == 'Active' ?
                                'Unpublish' : 'Publish' }}
                            </button>
                        </td>
                        <td>
                            <button class="btn btn-danger" @click="deleteQuiz(quiz.quiz_id)">
                                <i class="fa-solid fa-trash" style="margin-right: 4px;"></i>Delete
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
        <div class="pop-out" v-if="showPublish">
            <h3 style="text-align: center;">Publish Quiz</h3>
            <p>Are you sure you want to {{ Quizediting ? 'unpublish' : 'publish' }} this quiz?</p>
            <p>This action will {{ Quizediting ? 'unpublish' : 'publish' }} the quiz and make it available to students.
            </p>
            <p>Quiz Name: <strong>{{ quiz.quiz_name }}</strong></p>
            <p v-if="!Quizediting" style="display: flex; align-items: center;justify-content: center; "><strong><input type="checkbox"
                        v-model="showPublishLater" style="margin-right: 4px;" :disabled="Quizediting">Do you want to
                    publish this quiz later?</strong></p>
            <div id="data-date" v-if="showPublishLater"
                style="display: flex;align-items: center;justify-content: center; gap: 10px;">
                <label for="date">Quiz Date:</label>
                <input type="date" id="date" v-model="quiz.publishDate"
                    style="width: 200px; padding: 5px; border-radius: 5px; border: 1px solid green;"
                    :disabled="Quizediting">
            </div>
            <div id="row">

                <button class="btn btn-success" @click="togglePublish(quiz.quiz_id)">{{ Quizediting ? 'Unpublish' :
                    'Publish' }}</button>
                <button class="btn btn-danger" style="background-color: red;"
                    @click="showPublish = false">Cancel</button>
            </div>
        </div>
        <!-- Pop-out Form -->
        <div id="card" class="pop-out" v-if="showForm">
            <form @submit.prevent="saveQuiz" id="basic-form">
                <h3 style="text-align: center;">{{ editing ? "Edit Quiz" : "Add Quiz" }}</h3>
                <div id="row">
                    <div id="data">
                        <label for="Quiz">Quiz Name</label>
                        <input type="text" v-model="form.quiz_name" required>
                    </div>
                    <div id="data">
                        <label for="Duration">Duration</label>
                        <input type="text" name="duration" id="duration" v-model="form.duration"
                            placeholder="Enter in Minutes...">
                    </div>
                </div>
                <div id="row">
                    <div id="data">
                        <label for="premium">Premium</label>
                        <select id="value" v-model="form.premium">
                            <option value="Free">Free</option>
                            <option value="Premium">Premium</option>
                        </select>
                    </div>
                    <div id="data">
                        <label for="price">Price</label>
                        <div class="input-group ">
                            <span class="input-group-text">₹</span>
                            <input type="text" class="form-control" aria-label="Amount (to the nearest Rupee)"
                                v-model="form.price" :disabled="isPriceDisabled">
                            <span class="input-group-text">.00</span>
                        </div>
                    </div>
                </div>
                <div id="row">
                    <div id="data">
                        <label for="chapter">Chapter</label>
                        <input type="text" v-model="form.chapter_id" readonly>
                    </div>
                    <div id="data">
                        <label for="subject">Subject</label>
                        <input type="text" name="subject" id="subject" v-model="subject.subject_id" readonly>
                    </div>
                </div>
                <div id="data">
                    <label for="Description">Description</label>
                    <textarea v-model="form.description" rows="5" placeholder="Any Relevant Messages..."
                        style="resize: none;"></textarea>
                </div>
                <div id="row">
                    <button type="submit" class="btn btn-success">Save</button>
                    <button type="button" class="btn btn-danger" style="background-color: red;"
                        @click="closeForm">Cancel</button>
                </div>
            </form>
        </div>

        <div class="btns" @click="openForm"><i class="fa-solid fa-add"></i> Add Quizzes</div>
    </div>
</template>

<script>
import apiClient from '../api';

export default {
    data() {
        return {

            chapter: {},
            showPublishLater: false,
            subject: {},
            quizzes: [],
            showForm: false,
            showPublish: false,
            publishing: false,
            editing: false,
            Quizediting: false,
            quiz: {
                quiz_id: null,
                quiz_name: "",
                description: "",
                chapter_id: "",
                subject_id: "",
                duration: "",
                premium: "Free",
                price: "0",
                publishDate: null,

            },
            form: {
                quiz_id: null,
                quiz_name: "",
                description: "",
                chapter_id: "",
                subject_id: "",
                price: "",
                premium: ""

            }
        };
    },
    computed: {
        isPriceDisabled() {
            if (this.form.premium === "Free") {
                this.form.price = "0";  // Automatically set price to 0 when Free is selected
                return true;
            }
            return false;
        }
    },
    watch: {
        showPublishLater(newValue) {
            if (!newValue && this.quiz) {
                this.quiz.publishDate = null; // Reset publish date if checkbox is unchecked
            }
        }
    },
    methods: {
        publishQuiz(quizId) {
            const quiz = this.quizzes.find(q => q.quiz_id === quizId);
            if (quiz) {
                this.showPublish = true;
                // Determine if we are editing an active quiz
                this.form.quiz_id = quizId; // Set the quiz ID in the form
                this.quiz = quiz;
                // store selected quiz
                this.showPublishLater = !!quiz.publishDate; // true if this quiz already has a date
                this.Quizediting = quiz.status === 'Active'; // Store the quiz details for confirmation
            }
        },
        async togglePublish(quizId) {
            const quiz = this.quizzes.find(q => q.quiz_id === quizId);
            if (!quiz) return;

            try {
                let endpoint;
                let payload = {};

                if (quiz.status === 'Active') {
                    // Currently active → unpublish
                    endpoint = `/admin/quizes/${quizId}/unpublish`;
                } else {
                    // Currently inactive → publish
                    endpoint = `/admin/quizes/${quizId}/publish`;

                    // If date is given, schedule; else publish immediately
                    if (quiz.publishDate) {
                        payload.publishDate = quiz.publishDate;
                    }
                }

                await apiClient.post(endpoint, payload, { withCredentials: true });

                // Update status locally
                quiz.status = (quiz.status === 'Active') ? 'Inactive' : 'Active';
                this.showPublish = false;

            } catch (error) {
                console.error("Error toggling publish status:", error);
            }
        },

        async deleteQuiz(quizId) {
            if (confirm("Are you sure you want to delete this Quiz?")) {

                try {
                    await apiClient.delete(`/admin/quizes/${quizId}`, {
                        withCredentials: true
                    });
                    this.quizzes = this.quizzes.filter(quiz => quiz.quiz_id !== quizId);
                } catch (error) {
                    console.error("Error deleting chapter:", error);
                }
            }
        },

        async fetchData() {
            try {
                const { subjectId, chaptereeId } = this.$route.params;
                const response = await apiClient.get(`/admin/Dashboard/${subjectId}/${chaptereeId}/Quiz`);
                this.chapter = response.data.chapter;
                this.quizzes = response.data.quizzes;
                this.subject = response.data.subject;
                this.form.chapter_id = this.chapter.chapter_id;
                this.form.subject_id = this.subject.subject_id;
            } catch (error) {
                console.error("Error fetching data:", error);
            }
        },

        editQuiz(quiz) {
            this.form = { ...quiz }; // Copy quiz details to form
            this.editing = true;
            this.showForm = true;
        },


        openForm() {
            this.showForm = true;
            this.editing = false;
            this.form = { quiz_id: null, quiz_name: "", description: "", chapter_id: this.chapter.chapter_id, subject_id: this.subject.subject_id, premium: "", price: "" };
        },
        closeForm() {
            this.showForm = false;
            this.form = { quiz_id: null, quiz_name: "", description: "", chapter_id: this.chapter.chapter_id, subject_id: this.subject.subject_id, premium: "", price: "" };
        },
        async saveQuiz() {

            try {
                const endpoint = this.editing ? `/admin/quizes/${this.form.quiz_id}` : "/admin/quizes";
                const method = this.editing ? "put" : "post";
                await apiClient[method](endpoint, this.form, {
                    withCredentials: true
                });
                this.fetchData();
                this.closeForm();
            } catch (error) {
                console.error("Error saving quiz:", error);
            }
        }

    },
    mounted() {
        this.fetchData();
    }
};
</script>



<style scoped>
table i:hover {
    cursor: pointer;
    color: rgb(242, 18, 18);
}

.pop-out .btn,
.btns {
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
    max-height: 400px;
    overflow: auto;
    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
    z-index: 100;
}

#data {
    display: flex;
    flex-direction: column;
    margin: 10px;
}

#data label {
    margin: 5px;
    font-weight: bold;
}

#data select {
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
    width: 400px;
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