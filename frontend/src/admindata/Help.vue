<template>
    <div id="card">
        <!-- Reply Modal -->
        <div v-if="showReplyModal" class="modal-backdrop" @click.self="closeReplyModal">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h5 class="modal-title">Reply to Issue</h5>
                        <button type="button" class="btn-close" @click="closeReplyModal"></button>
                    </div>
                    <div class="modal-body">
                        <div class="mb-2">
                            <label>Email</label>
                            <input type="email" class="form-control" v-model="replyForm.email" readonly>
                        </div>
                        <div class="mb-2">
                            <label>Subject</label>
                            <input type="text" class="form-control" v-model="replyForm.subject">
                        </div>
                        <div class="mb-2">
                            <label>Message</label>
                            <textarea class="form-control" v-model="replyForm.message" rows="4"></textarea>
                        </div>
                        <div class="mb-2">
                            <label>Status</label>
                            <div>
                                <button type="button" class="btn btn-outline-primary me-2"
                                    :class="{active: replyForm.status==='pending'}"
                                    @click="replyForm.status='pending'">Active</button>
                                <button type="button" class="btn btn-outline-warning me-2"
                                    :class="{active: replyForm.status==='under-process'}"
                                    @click="replyForm.status='under-process'">Under-process</button>
                                <button type="button" class="btn btn-outline-success"
                                    :class="{active: replyForm.status==='solved'}"
                                    @click="replyForm.status='solved'">Solved</button>
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer" style="display: flex;align-items: center;gap: 20px;">
                        <button class="btn btn-secondary" @click="closeReplyModal">Discard</button>
                        <button class="btn btn-primary" @click="sendReply">Send</button>
                    </div>
                </div>
            </div>
        </div>

        <ul class="nav nav-tabs" id="myTab" role="tablist">
            <li class="nav-item" role="presentation">
                <button class="nav-link active" id="active-tab" data-bs-toggle="tab" data-bs-target="#active-tab-pane"
                    type="button" role="tab" aria-controls="active-tab-pane" aria-selected="true">Active</button>
            </li>
            <li class="nav-item" role="presentation">
                <button class="nav-link" id="underprocess-tab" data-bs-toggle="tab" data-bs-target="#underprocess-tab-pane"
                    type="button" role="tab" aria-controls="underprocess-tab-pane" aria-selected="false">Under-process</button>
            </li>
            <li class="nav-item" role="presentation">
                <button class="nav-link" id="solved-tab" data-bs-toggle="tab" data-bs-target="#solved-tab-pane"
                    type="button" role="tab" aria-controls="solved-tab-pane" aria-selected="false">Solved</button>
            </li>
        </ul>
        <div class="tab-content" id="myTabContent">
            <div class="tab-pane fade show active" id="active-tab-pane" role="tabpanel" aria-labelledby="active-tab" tabindex="0">
                <div class="accordion" id="accordionActive">
                    <div v-for="(issue, idx) in filteredIssues('pending')" :key="issue.help_id" class="accordion-item">
                        <h2 class="accordion-header">
                            <button class="accordion-button" type="button" :data-bs-toggle="'collapse'"
                                :data-bs-target="'#collapseActive' + idx" :aria-expanded="idx === 0 ? 'true' : 'false'"
                                :aria-controls="'collapseActive' + idx">
                                <div style="display: flex; justify-content: space-between; width: 95%;">
                                    <div>
                                        <strong>From:</strong> <code>{{ issue.help_needed_email }}</code>
                                    </div>
                                    <div>
                                        <strong>Issue:</strong> <code>{{ issue.help_subject }}</code>
                                    </div>
                                    <div>
                                        <strong>Date:</strong> <code>{{ issue.created_at ? issue.created_at : 'N/A' }}</code>
                                    </div>
                                </div>
                            </button>
                        </h2>
                        <div :id="'collapseActive' + idx" class="accordion-collapse collapse" :class="{ show: idx === 0 }"
                            data-bs-parent="#accordionActive">
                            <div class="accordion-body">
                                <div style="margin-bottom: 10px;">
                                    <strong>To:</strong> <code>admin@iqarena.com</code>
                                </div>
                                <div style="margin-bottom: 10px;">
                                    <strong>Issue-id: </strong><code>{{ issue.help_id }}</code>
                                    <span>
                                        <i style="margin-left: 4px;cursor: pointer;" class="fa-regular fa-copy"
                                            @click="CopyToclipboard(issue.help_id)"></i>
                                    </span>
                                </div>
                                <div>
                                    <p>{{ issue.help_description }}</p>
                                </div>
                                <div>
                                    <button type="button" class="btn btn-light" style="display: flex;align-items: center;"
                                        @click="openReplyModal(issue)">
                                        <i class="fa-solid fa-reply" style="margin-right: 10px;"></i>Reply
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div v-if="filteredIssues('pending').length === 0" class="p-3 text-muted">No active issues.</div>
                </div>
            </div>
            <div class="tab-pane fade" id="underprocess-tab-pane" role="tabpanel" aria-labelledby="underprocess-tab" tabindex="0">
                <div class="accordion" id="accordionUnderProcess">
                    <div v-for="(issue, idx) in filteredIssues('under-process')" :key="issue.help_id" class="accordion-item">
                        <h2 class="accordion-header">
                            <button class="accordion-button" type="button" :data-bs-toggle="'collapse'"
                                :data-bs-target="'#collapseUnderProcess' + idx" :aria-expanded="idx === 0 ? 'true' : 'false'"
                                :aria-controls="'collapseUnderProcess' + idx">
                                <div style="display: flex; justify-content: space-between; width: 95%;">
                                    <div>
                                        <strong>From:</strong> <code>{{ issue.help_needed_email }}</code>
                                    </div>
                                    <div>
                                        <strong>Issue:</strong> <code>{{ issue.help_subject }}</code>
                                    </div>
                                    <div>
                                        <strong>Date:</strong> <code>{{ issue.created_at ? issue.created_at : 'N/A' }}</code>
                                    </div>
                                </div>
                            </button>
                        </h2>
                        <div :id="'collapseUnderProcess' + idx" class="accordion-collapse collapse" :class="{ show: idx === 0 }"
                            data-bs-parent="#accordionUnderProcess">
                            <div class="accordion-body">
                                <div style="margin-bottom: 10px;">
                                    <strong>To:</strong> <code>admin@iqarena.com</code>
                                </div>
                                <div style="margin-bottom: 10px;">
                                    <strong>Issue-id: </strong><code>{{ issue.help_id }}</code>
                                    <span>
                                        <i style="margin-left: 4px;cursor: pointer;" class="fa-regular fa-copy"
                                            @click="CopyToclipboard(issue.help_id)"></i>
                                    </span>
                                </div>
                                <div>
                                    <p>{{ issue.help_description }}</p>
                                </div>
                                <div>
                                    <button type="button" class="btn btn-light" style="display: flex;align-items: center;"
                                        @click="openReplyModal(issue)">
                                        <i class="fa-solid fa-reply" style="margin-right: 10px;"></i>Reply
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div v-if="filteredIssues('under-process').length === 0" class="p-3 text-muted">No under-process issues.</div>
                </div>
            </div>
            <div class="tab-pane fade" id="solved-tab-pane" role="tabpanel" aria-labelledby="solved-tab" tabindex="0">
                <div class="accordion" id="accordionSolved">
                    <div v-for="(issue, idx) in filteredIssues('solved')" :key="issue.help_id" class="accordion-item">
                        <h2 class="accordion-header">
                            <button class="accordion-button" type="button" :data-bs-toggle="'collapse'"
                                :data-bs-target="'#collapseSolved' + idx" :aria-expanded="idx === 0 ? 'true' : 'false'"
                                :aria-controls="'collapseSolved' + idx">
                                <div style="display: flex; justify-content: space-between; width: 95%;">
                                    <div>
                                        <strong>From:</strong> <code>{{ issue.help_needed_email }}</code>
                                    </div>
                                    <div>
                                        <strong>Issue:</strong> <code>{{ issue.help_subject }}</code>
                                    </div>
                                    <div>
                                        <strong>Date:</strong> <code>{{ issue.created_at ? issue.created_at : 'N/A' }}</code>
                                    </div>
                                </div>
                            </button>
                        </h2>
                        <div :id="'collapseSolved' + idx" class="accordion-collapse collapse" :class="{ show: idx === 0 }"
                            data-bs-parent="#accordionSolved">
                            <div class="accordion-body">
                                <div style="margin-bottom: 10px;">
                                    <strong>To:</strong> <code>admin@iqarena.com</code>
                                </div>
                                <div style="margin-bottom: 10px;">
                                    <strong>Issue-id: </strong><code>{{ issue.help_id }}</code>
                                    <span>
                                        <i style="margin-left: 4px;cursor: pointer;" class="fa-regular fa-copy"
                                            @click="CopyToclipboard(issue.help_id)"></i>
                                    </span>
                                </div>
                                <div>
                                    <p>{{ issue.help_description }}</p>
                                </div>
                                <div>
                                    <button type="button" class="btn btn-light" style="display: flex;align-items: center;"
                                        @click="openReplyModal(issue)">
                                        <i class="fa-solid fa-reply" style="margin-right: 10px;"></i>Reply
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div v-if="filteredIssues('solved').length === 0" class="p-3 text-muted">No solved issues.</div>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
import apiClient from '../api';

export default {
    name: 'Help',
    data() {
        return {
            issues: [],
            
            showReplyModal: false,
            replyForm: {
                email: '',
                subject: '',
                message: '',
                status: 'pending',
                help_id: null,
            },
        };
    },
    methods: {
        CopyToclipboard(issueID) {
            navigator.clipboard.writeText(issueID).then(() => {
                alert('Issue ID copied to clipboard');
            }).catch(err => {
                console.error('Failed to copy text: ', err);
            });
        },

        async fetchHelpIssues() {
            try {
                const response = await apiClient.get('/admin/Dashboard/helpsol');
                this.issues = response.data;
            } catch (error) {
                console.error('Error fetching help issues:', error);
                this.issues = [];
            }
        },
        filteredIssues(status) {
            if (status === 'pending') {
                // Show both 'pending' and 'active' as 'Active'
                return this.issues.filter(issue => issue.status.toLowerCase() === 'pending' || issue.status.toLowerCase() === 'active');
            }
            if (status === 'under-process') {
                return this.issues.filter(issue => issue.status.toLowerCase() === 'under-process');
            }
            if (status === 'solved') {
                return this.issues.filter(issue => issue.status.toLowerCase() === 'solved');
            }
            return [];
        },
        openReplyModal(issue) {
            this.replyForm.email = issue.help_needed_email;
            this.replyForm.subject = issue.help_subject;
            this.replyForm.message = '';
            this.replyForm.status = issue.status || 'pending';
            this.replyForm.help_id = issue.help_id;
            this.showReplyModal = true;
        },
        closeReplyModal() {
            this.showReplyModal = false;
        },
        async sendReply() {
            try {
                // Example API call, adjust endpoint and payload as needed
                await apiClient.post('/admin/Dashboard/reply', {
                    help_id: this.replyForm.help_id,
                    email: this.replyForm.email,
                    subject: this.replyForm.subject,
                    message: this.replyForm.message,
                    status: this.replyForm.status,
                });
                alert('Reply sent successfully!');
                this.closeReplyModal();
                this.fetchHelpIssues();
            } catch (error) {
                alert('Failed to send reply.');
                console.error(error);
            }
        },
     
    },
    mounted() {
       
        this.fetchHelpIssues();
    },
    watch: {
        '$route'(to, from) {
            this.fetchHelpIssues();
        }
    },
};
</script>

<style scoped>
#card {
    padding: 20px;
    background: #f1f2f6;
    border-radius: 15px;
    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);
    gap: 50px;
    margin-bottom: 20px;
}
.modal-backdrop {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(0,0,0,0.3);
    z-index: 1050;
    display: flex;
    align-items: center;
    justify-content: center;
}
.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
}
.modal-dialog {
    max-width: 500px;
    width: 100%;
    margin: 0 20px;
    background: white;
    border-radius: 10px;
    padding: 20px;
    box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.1);

}
</style>