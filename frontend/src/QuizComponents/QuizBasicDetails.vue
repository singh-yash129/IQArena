<template>
    <div id="card">
        <div class="card" style="width: 18rem;" v-for="subject in subjects" :key="subject.subject_id">
            <img :src="getSubjectImage(subject.subject_image)" class="card-img-top" alt="..." height="150px">

            <div class="card-body">
                <h5 class="card-title">{{ subject.subject_name }} | {{ subject.subject_level }}</h5>
                <p class="card-text" style="height: 37px;">{{ subject.subject_description }}
                </p>

                <div class="btn-group" role="group" aria-label="Basic mixed styles example">
                    <button class="btn btn-primary"
                        @click="$router.push(`/admin-panel/Dashboard/${subject.subject_id}/chapterSetup`)">Procced</button>

                    <button type="button" class="btn btn-warning"
                        @click="editSubject(subject)">
                        <i class="fa-solid fa-edit" style="margin-right: 5px;"></i> Edit
                    </button>

                    <button type="button" class="btn btn-danger"
                        @click="deleteSubject(subject.subject_id)">
                        <i class="fa-solid fa-trash" style="margin-right: 5px;"></i> Delete
                    </button>

                </div>
            </div>
        </div>
        <div class="card" style="width: 18rem;">
            <img src="@/assets/upload.png" class="card-img-top" alt="..." height="150px">
            <div class="card-body">
                <h5 class="card-title">ADD MORE SUBJECTS</h5>
                <p class="card-text">Click below to add a new subject to the admin panel!</p>
                <button class="btn btn-success" @click="showCard()"><i class="fa-solid fa-add"
                        style="margin-right: 5px;"></i> Add
                    More</button>

            </div>
        </div>
    </div>

    <div class="pop-out" v-if="showForm">
        <h2 style="text-align: center;">Basic Setups</h2>
        <form @submit.prevent="submitForm">
            <div id="data">
                <label for="banner">Banner</label>
                <input type="file" id="banner" accept="image/*" @change="onFileChange" hidden>
                <img :src="image" alt="Preview" height="200" id="preview"
                    style="padding: 5px;border: 1px solid green; border-radius: 10px;" @click="upload">
            </div>
            <div id="row">
                <div id="data">
                    <label>Select Level</label>
                    <select v-model="form.subject_level">
                        <option v-for="level in levels" :key="level" :value="level">{{ level }}</option>
                    </select>
                </div>
                <div id="data">

                    <label>Select Subject</label>
                    <select v-model="form.subject_name">
                        <option v-for="subject in availableSubjects" :key="subject" :value="subject">{{ subject }}
                        </option>
                    </select>
                </div>
            </div>
            <div id="data">
                <label>Description</label>
                <textarea style="height: 107px;resize: vertical;" v-model="form.subject_description"
                    placeholder="Any Relevant Messages ..."></textarea>
            </div>
            <div id="row">
                <button
                    style="padding: 10px;width: 200px;border-radius: 5px;border: 1px solid green;background: green;color: white;">Save</button>
                <button
                    style="padding: 10px;width: 200px;;border-radius: 5px;border: 1px solid red;background: red;color: white;"
                    @click="closeout">Cancel</button>
            </div>
        </form>
    </div>
</template>

<script>
import apiClient from '../api';
import upload from '@/assets/upload.png';

export default {
    name: 'QuizBasicDetails',
    data() {
        return {
            subjects: [],
            showForm: false,
           
            isEditing: false, // Flag for edit mode
            image: upload,
            form: {
                subject_id: null,
                subject_name: '',
                subject_description: '',
                subject_level: '',
                subject_image: ''
            },
            levels: [
                "Class 8", "Class 9", "Class 10", "Class 11", "Class 12", "Doctorate", "Engineering", "Medical", "UPSC", "SSC", "Banking", "Railway", "NEET UG", "JEE", "AIIMS", "GATE", "CAT", "GRE", "GMAT", "CLAT", "NDA", "CDS"
            ],
            availableSubjects: [
                "Physics", "Chemistry", "Maths", "Biology", "English", "Hindi", "Sanskrit", "History", "Geography", "Political Science", "Economics", "Civics", "Computer Science", "Physical Education", "Accountancy", "Business Studies", "Entrepreneurship", "Home Science", "Fine Arts", "Music", "Dance", "Drama", "Painting", "Sculpture", "Photography", "Fashion Designing", "Interior Designing", "Textile Designing", "Jewellery Designing", "Graphic Designing", "Animation", "VFX", "Film Making", "Acting", "Direction", "Cinematography", "Editing", "Other"
            ]
        };
    },
    methods: {


        async fetchSubjects() {
            try {
                const response = await apiClient.get('/admin/Dashboard/generateQuiz');
                this.subjects = response.data.subjects;
            } catch (error) {
                console.error("Error fetching subjects:", error);
            }
        },

        getSubjectImage(imageName) {
            return imageName ? `/uploads/${imageName}` : require("@/assets/upload.png");
        },

        onFileChange(e) {
            const file = e.target.files[0];
            if (!file) return;

            this.image = URL.createObjectURL(file); // Preview image

            const reader = new FileReader();
            reader.readAsDataURL(file);
            reader.onload = () => {
                this.form.subject_image = reader.result;
            };
        },

        upload() {
            document.getElementById('banner').click();
        },

        showCard() {
            this.isEditing = false;
            this.showForm = true;
            this.resetForm();
        },

        editSubject(subject) {
            this.isEditing = true;
            this.showForm = true;
            this.form = { ...subject };
            this.image = subject.subject_image ? this.getSubjectImage(subject.subject_image) : upload;
        },

        closeout() {
            this.showForm = false;
            this.resetForm();
        },

        resetForm() {
            this.form = { subject_id: null, subject_name: '', subject_description: '', subject_level: '', subject_image: '' };
            this.image = upload;
        },

        async submitForm() {
            try {
                const endpoint = this.isEditing
                    ? `/admin/Dashboard/generateQuiz/${this.form.subject_id}`
                    : `/admin/Dashboard/generateQuiz`;

                const method = this.isEditing ? "put" : "post";

                await apiClient[method](endpoint, this.form, {
                    headers: {
                        "Content-Type": "application/json",
                      
                    },
                    withCredentials: true
                });

                this.fetchSubjects();
                this.closeout();
            } catch (error) {
                console.error("Error submitting form:", error);
            }
        },

        async deleteSubject(subjectId) {
            if (confirm("Are you sure you want to delete this subject?")) {
                try {
                    await apiClient.delete(`/admin/Dashboard/generateQuiz/${subjectId}`, {
                        withCredentials: true
                    });
                    this.fetchSubjects();
                } catch (error) {
                    console.error("Error deleting subject:", error);
                }
            }
        }
    },

    mounted() {
        this.fetchSubjects();
    }
};
</script>


<style scoped>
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
.card-text{

display: block;
    overflow: hidden;
    text-overflow: ellipsis;
    max-height: 2.5em;
    line-height: 1.3em;
    position: relative;

}
#data select {
    margin: 5px;
    padding: 5px;
    border-radius: 5px;
    border: 1px solid green;
    width: 200px;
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
    padding: 5px;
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