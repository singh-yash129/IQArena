<template>
    <div id="chapter-setup">
        <div id="card" style="justify-content: center;display: block;">
            <div id="row">
                <div id="data">
                    <h4><i class="fa-solid fa-book"></i>{{ subject.subject_name }}</h4>
                </div>
                <div id="data">
                    <h4><i class="fa-solid fa-graduation-cap"></i>Class {{ subject.subject_level }}</h4>
                </div>
                <div id="data">
                    <h4><i class="fa-solid fa-circle-info"></i>{{ chapters.length }} Chapters</h4>
                </div>
            </div>
            <p>{{ subject.subject_description }}</p>
        </div>

        <div id="card">
            <table>
                <thead>
                    <tr>
                        <th>Chapter ID</th>
                        <th>Chapter Name</th>
                        <th>Total Quizzes</th>
                        <th>Subject ID</th>
                        <th>Action</th>
                        <th>Action</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="chapter in chapters" :key="chapter.chapter_id">
                        <td>{{ chapter.chapter_id }}</td>
                        <td>{{ chapter.chapter_name }}</td>
                        <td>{{ chapter.quiz_count }}</td>
                        <td>{{ chapter.subject_id }}</td>
                        <td>
                            <button class="btn btn-light" @click="editChapter(chapter)">
                                <i class="fa-solid fa-edit" style="margin-right: 4px;"></i>Edit
                            </button>
                        </td>
                        <td>
                            <button class="btn btn-primary" @click="$router.push(`/admin-panel/Dashboard/${chapter.subject_id}/${chapter.chapter_id}/Quiz`)">
                                <i class="fa-solid fa-add" style="margin-right: 4px;"></i>Quizzes
                            </button>
                        </td>
                        <td>
                            <button class="btn btn-danger" @click="deleteChapter(chapter.chapter_id)">
                                <i class="fa-solid fa-trash" style="margin-right: 4px;"></i>Delete
                            </button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- Pop-out Form -->
        <div id="card" class="pop-out" v-if="showForm">
            <form @submit.prevent="saveChapter" id="basic-form">
                <h3 style="text-align: center;">{{ editing ? "Edit Chapter" : "Add Chapter" }}</h3>
                <div id="row">
                    <div id="data">
                        <label for="chapter">Chapter Name</label>
                        <input type="text" v-model="form.chapter_name" required>
                    </div>
                    <div id="data">
                        <label for="subject">Subject</label>
                        <input type="text" v-model="form.subject_id" readonly>
                    </div>
                </div>
                <div id="data">
                    <label for="Description">Description</label>
                    <textarea v-model="form.description" rows="5" placeholder="Any Relevant Messages..." style="resize: none;"></textarea>
                </div>
                <div id="row">
                    <button type="submit" style="padding: 10px;width: 200px;border-radius: 5px;border: 1px solid green;background: green;color: white;">
                        Save
                    </button>
                    <button type="button" style="padding: 10px;width: 200px;border-radius: 5px;border: 1px solid red;background: red;color: white;" @click="closeForm">
                        Cancel
                    </button>
                </div>
            </form>
        </div>

        <div class="btns" @click="openForm"><i class="fa-solid fa-add"></i> Add Chapter</div>
    </div>
</template>

<script>
import apiClient from '../api'; // Import your API client

export default {
    data() {
        return {
          
            subject: {},
            chapters: [],
            showForm: false,
            editing: false,
            form: {
                chapter_id: null,
                chapter_name: "",
                description: "",
                subject_id: ""
            }
        };
    },
    methods: {
        async fetchData() {
            try {
                const subjectId = this.$route.params.subjectId; // Get subject_id from route
                const response = await apiClient.get(`/admin/Dashboard/${subjectId}/chapterSetup`);
                this.subject = response.data.subject;
                this.chapters = response.data.chapters;
                this.form.subject_id = this.subject.subject_id;
            } catch (error) {
                console.error("Error fetching data:", error);
            }
        },
    
        openForm() {
            this.showForm = true;
            this.editing = false;
            this.form = { chapter_id: null, chapter_name: "", description: "", subject_id: this.subject.subject_id };
        },
        closeForm() {
            this.showForm = false;
            this.form = { chapter_id: null, chapter_name: "", description: "", subject_id: this.subject.subject_id };
        },
        editChapter(chapter) {
            this.form = { ...chapter };
            this.editing = true;
            this.showForm = true;
        },
        async saveChapter() {
            // Ensure CSRF token is set before making requests
            try {
                if (this.editing) {
                    await apiClient.put(`/admin/chapters/${this.form.chapter_id}`, this.form, {
                        withCredentials: true
                    });
                } else {
                    await apiClient.post("/admin/chapters", this.form, {
                        withCredentials: true
                    });
                   
                }
                this.fetchData();
                this.closeForm();
            } catch (error) {
                console.error("Error saving chapter:", error);
            }
        },
     
        async deleteChapter(chapterId) {
            if (confirm("Are you sure you want to delete this chapter?")) {
              
                try {
                    await apiClient.delete(`/admin/chapters/${chapterId}`, {
                      
                        withCredentials: true
                    });
                    this.chapters = this.chapters.filter(chapter => chapter.chapter_id !== chapterId);
                } catch (error) {
                    console.error("Error deleting chapter:", error);
                }
            }
        }
    },
    async mounted() {
        this.fetchData();
    }
};
</script>


<style scoped>
table i:hover {
    cursor: pointer;
    color: rgb(242, 18, 18);
}

.pop-out .btn,.btns {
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