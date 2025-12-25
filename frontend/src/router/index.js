import { createRouter, createWebHistory } from 'vue-router';

// Import Views
import Home from '../views/Home.vue';
import About from '../views/About.vue';
import Success from '../views/Success.vue';
import Privacy from '../views/Privacy.vue';
import Contact from '../views/Contact.vue';

// Auth Components
import Login from '../components/Login.vue';
import Forgot from '../components/Forgot.vue';
import adminLogin from '../components/adminLogin.vue';

// User Components
import User from '../components/UserDashboard.vue';
import Dashboard from '@/userdata/Dashboard.vue';
import Badges from '@/userdata/Badges.vue';
import Analysis from '@/userdata/Analysis.vue';
import Lead from '@/userdata/Lead.vue';
import Profile from '@/userdata/Profile.vue';
import Settings from '@/userdata/Settings.vue';
import Payment from '../QuizComponents/Payment.vue';

// Admin Components
import Admin from '../components/AdminDashboard.vue';
import DashboardAdmin from '@/admindata/DashboardAdmin.vue';
import GenerateQuizVue from '@/admindata/GenerateQuiz.vue';
import Helpsol from '../admindata/Help.vue';
import QuizAnalystics from '../admindata/QuizAnalystics.vue';
import Overview from '../admindata/Overview.vue';
import UserAnalytics from '../admindata/UserAnalytics.vue';
import Earning from '../admindata/Earning.vue';

// Quiz Components
import QuizTest from "../components/QuizTaker.vue";
import QuizStartting from '../QuizComponents/QuizStartting.vue';
import QuizBais from "../QuizComponents/QuizBasicDetails.vue"
import chapterSetup from '../QuizComponents/Chaptersetup.vue'
import Question from '../QuizComponents/Questionsetup.vue'
import Quizes from '../QuizComponents/QuizSETUP.vue'
import QuizCollection from '../QuizComponents/QuizCollection.vue'
import { compile } from 'vue';


// Search Admin
import SearchUser from '../admindata/SearchUser.vue';
import SearchQuiz from '../admindata/SearchQuizzes.vue';
import SearchChapter from '../admindata/SearchChapter.vue';
import SearchSubject from '../admindata/SearchSubject.vue';


const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/login', name: 'Login', component: Login },
  { path: '/admin/login', name: 'adminLogin', component: adminLogin },
  { path: '/user/forgotPassword', name: 'forgot', component: Forgot },
  { path: '/about', name: 'About', component: About },
  { path: '/privacy', name: 'Privacy', component: Privacy },
  { path: '/user/commonIssues', name: 'Contact', component: Contact },

  // Admin Routes
  {
    path: '/admin-panel/Dashboard',
    component: Admin,
    children: [
      { path: '', name: "DashboardAdmin", component: DashboardAdmin }, // Default child
      { path: 'generateQuiz', name: "GenerateQuiz", component: GenerateQuizVue },
      { path: 'helpsol', name: "Helpsol", component: Helpsol },
      { path: "QuizAnalytics", name: "QuizAnalytics", component: QuizAnalystics },
      { path: "Overview", name: "Overview", component: Overview },
      { path: "UserAnalytics", name: "UserAnalytics", component: UserAnalytics },
      { path: "Earning", name: "Earning", component: Earning },
      {path: "QuizBais", name: "QuizBais", component: QuizBais},
      {path:":subjectId/chapterSetup", name: "chapterSetup", component: chapterSetup},
      {path:":subjectId/:chaptereeId/Quiz", name: "QuizSetup", component: Quizes},
      {path:":quizId/Question", name:"Question", component: Question},
      {path: "UserAnalytics/:userId", name: "SearchUser", component: SearchUser },
      {path: "QuizAnalytics/:quizId", name: "SearchQuiz", component: SearchQuiz },
      {path: "Chapter/:chapterId", name: "SearchChapter", component: SearchChapter },
      {path: "Subject/:subjectId", name: "SearchSubject", component: SearchSubject },
    ]
  },

  // User Routes
  {
    path: '/user/:username/dashboard',
    component: User,
    children: [
      { path: '', name: 'Dashboard', component: Dashboard }, // Default child
      { path: 'dashboard', component: Dashboard },
      { path: 'badges', name: 'Badges', component: Badges },
      { path: 'analysis', name: 'Analysis', component: Analysis },
      { path: 'lead', name: 'Lead', component: Lead },
      { path: 'profile', name: 'Profile', component: Profile },
      { path: 'settings', name: 'Settings', component: Settings },
      { path: 'payment', name: 'Payment', component: Payment },
      { path: 'quiz', name: 'QuizCollection', component: QuizCollection },
      { path: 'QuizStartting/:quizId', name: 'QuizStartting', component: QuizStartting },
    ]
  },
  
  // Quiz Routes
  { path: '/user/QuizTest/:quizId/:username', name: 'QuizTest', component: QuizTest },

  { path: '/user/QuizTest/:quizId/:username/success', name: "Success", component: Success },
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;
