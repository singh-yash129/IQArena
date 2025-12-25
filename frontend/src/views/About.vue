<template>
  <div class="about">
    <header>
      <span class="back-icon" @click="goBack">
        <span class="material-symbols-outlined">arrow_back</span>
      </span>
      <h1>About Quiz Master</h1>
    </header>
    <main>
      <section>
        <p>
          Welcome to Quiz Master! This app is designed to provide a seamless and engaging quiz experience for users of all ages. Whether you're a student preparing for exams, a professional looking to test your skills, or just someone who loves trivia, Quiz Master has something for you.
        </p>
        <p>
          Our platform offers a wide variety of quiz topics, ranging from science and history to pop culture and current events. Each quiz is carefully curated to challenge your knowledge and help you learn new facts in a fun and interactive way.
        </p>
        <p>
          <strong>Key Features:</strong>
        </p>
        <ul>
          <li><strong>Multi-User Support:</strong> Create an account, track your progress, and compete with friends and other users.</li>
          <li><strong>Admin Control:</strong> Our admin, also known as the quiz master, ensures that the content is always up-to-date and adds new quizzes regularly.</li>
          <li><strong>Variety of Topics:</strong> Explore quizzes in various subjects like Math, Science, History, Literature, and more.</li>
          <li><strong>Real-Time Feedback:</strong> Get instant feedback on your quiz performance and see how you rank among other users.</li>
          <li><strong>Interactive Interface:</strong> Enjoy a user-friendly and engaging interface designed to enhance your quiz-taking experience.</li>
        </ul>
        <p>
          <strong>How It Works:</strong>
        </p>
        <p>
          After registering as a user, you can browse through available subjects and chapters. Select a quiz of your choice and start answering the questions. Each quiz is timed, and you can see your score immediately after completion. The admin regularly updates the quizzes to ensure the content remains relevant and challenging.
        </p>
        <p>
          <strong>Our Mission:</strong>
        </p>
        <p>
          At Quiz Master, our mission is to make learning enjoyable and accessible for everyone. We believe that quizzes are a powerful tool for reinforcing knowledge and encouraging critical thinking. Our goal is to provide a platform that not only tests your knowledge but also inspires you to learn more.
        </p>
        <p>
          <strong>Join Us:</strong>
        </p>
        <p>
          Whether you're here to learn, compete, or just have fun, Quiz Master is your ultimate quiz companion. Join our community of quiz enthusiasts today and start your journey towards becoming a quiz master yourself!
        </p>
      </section>
    </main>
    <footer>&copy;2024 IQArena. All rights reserved!</footer>
  </div>
</template>

<script>
export default {
  name: 'About',
  methods: {
    goBack() {
      window.history.back();
    },
  },
};
</script>

<style scoped>
.about {
  font-family: 'Roboto', sans-serif;
  padding: 24px 12px 80px 12px;
  min-height: 100vh;
  background: linear-gradient(135deg, #ede7f6 0%, #d1c4e9 100%);
  color: #fff;
  border-radius: 16px;
  box-shadow: 0 4px 24px rgba(108, 58, 215, 0.12);
  position: relative;
}

header {
  display: flex;
  align-items: center;
  justify-content: center;
  border-bottom: 2px solid #960fe0;
  padding-bottom: 16px;
  position: relative;
  background: transparent;
}

.back-icon {
  cursor: pointer;
  font-size: 24px;
  color: #6a0e8e;
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  padding: 8px 12px;
  border-radius: 50%;
  transition: background 0.2s;
}
.back-icon:hover {
  background: rgba(255,255,255,0.1);
}

h1 {
  flex-grow: 1;
  margin: 0;
  font-size: 2.2em;
  text-align: center;
  color: #484747;
  letter-spacing: 1px;
}

main {
  margin-top: 28px;
}

section {
  text-align: left;
  max-width: 800px;
  margin: 0 auto;
  padding: 32px 24px;
  border-radius: 12px;
  background: #f8f6ff;
  color: #3d246c;
  box-shadow: 0 2px 12px rgba(108, 58, 215, 0.07);
}

p {
  margin: 14px 0;
  line-height: 1.7;
  font-size: 1.08em;
}

ul {
  list-style-type: disc;
  padding-left: 28px;
  text-align: left;
  margin-bottom: 18px;
}

li {
  margin: 7px 0;
  font-size: 1em;
}

.material-symbols-outlined {
  font-size: 28px;
  color: #e03dc5;
}

strong {
  font-weight: bold;
  color: #6c3ad7;
}

footer {
  text-align: center;
  padding: 1rem;
  font-size: 0.95rem;
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #9660af;
  color: #fff;
  letter-spacing: 0.5px;
  z-index: 10;
  border-top-left-radius: 12px;
  border-top-right-radius: 12px;
}

@media screen and (max-width: 768px) {
  header {
    font-size: 15px;
    gap: 10px;
    padding-bottom: 10px;
  }
  h1 {
    font-size: 1.4em;
  }
  section {
    padding: 18px 8px;
  }
}

@media screen and (max-width: 480px) {
  h1 {
    font-size: 1.1em;
  }
  section {
    padding: 10px 2px;
  }
  .material-symbols-outlined {
    font-size: 20px;
  }
}
</style>
