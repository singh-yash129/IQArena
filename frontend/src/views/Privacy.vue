<template>
  <div class="privacy">
    <header>
      <span class="back-icon" @click="goBack">
        <span class="material-symbols-outlined">arrow_back</span>
      </span>
      <h1>Privacy Policy</h1>
    </header>
    <main>
      <section>
        <h2>Introduction</h2>
        <p>Welcome to Quiz Master! We value your privacy and are committed to protecting your personal
          information. This privacy policy explains how we collect, use, and disclose information about you
          when you use our services.</p>
      </section>
      <section>
        <h2>Information We Collect</h2>
        <p>We collect information about you when you register for an account, use our services, and interact
          with us. The types of information we may collect include:</p>
        <ul>
          <li><strong>Personal Information:</strong> Your name, email address, date of birth, and other
            registration details.</li>
          <li><strong>Quiz Data:</strong> Your quiz attempts, scores, and progress.</li>
          <li><strong>Device Information:</strong> Information about your device, including IP address,
            browser type, and operating system.</li>
          <li><strong>Usage Information:</strong> Information about how you use our services, including access
            times, pages viewed, and clicks.</li>
        </ul>
      </section>
      <section>
        <h2>How We Use Your Information</h2>
        <p>We use the information we collect to:</p>
        <ul>
          <li>Provide, maintain, and improve our services.</li>
          <li>Process your registration and manage your account.</li>
          <li>Personalize your experience and provide content and features that match your interests.</li>
          <li>Communicate with you about updates, promotions, and announcements.</li>
          <li>Monitor and analyze trends, usage, and activities in connection with our services.</li>
        </ul>
      </section>
      <section>
        <h2>Sharing Your Information</h2>
        <p>We may share your information with:</p>
        <ul>
          <li><strong>Service Providers:</strong> Third-party vendors and service providers that perform
            services on our behalf.</li>
          <li><strong>Legal Requirements:</strong> If required by law or in response to legal requests.</li>
          <li><strong>Business Transfers:</strong> In connection with a merger, acquisition, or sale of all or
            a portion of our assets.</li>
        </ul>
      </section>
      <section>
        <h2>Security</h2>
        <p>We take reasonable measures to protect your information from unauthorized access, use, or disclosure.
          However, no internet or email transmission is ever fully secure or error-free.</p>
      </section>
      <section>
        <h2>Your Choices</h2>
        <p>You can update your account information and preferences at any time by logging into your account
          settings. You may also opt-out of receiving promotional emails from us by following the instructions
          in those emails.</p>
      </section>
      <section>
        <h2>Children's Privacy</h2>
        <p>Our services are not intended for children under the age of 13. We do not knowingly collect personal
          information from children under 13. If we become aware that we have collected personal information
          from a child under 13, we will take steps to delete such information.</p>
      </section>
      <section>
        <h2>Changes to This Privacy Policy</h2>
        <p>We may update this privacy policy from time to time. We will notify you of any changes by posting the
          new privacy policy on our website and updating the effective date.</p>
      </section>
      <section>
        <h2>Contact Us</h2>
        <p>If you have any questions or concerns about this privacy policy, please contact us at:</p>
        <ul>
          <li><strong>Email:</strong> support@quizmaster.com</li>
          <li><strong>Address:</strong> 123 Quiz Master Lane, Knowledge City, 45678</li>
        </ul>
      </section>
      <footer>&copy;2024 IQArena. All rights reserved!</footer>
    </main>
  </div>
</template>

<script>
export default {
  name: 'Privacy',
  methods: {
    goBack() {
      window.history.back();
    },
  },
};
</script>

<style scoped>
.privacy {
  font-family: 'Roboto', sans-serif;
  padding: 20px;
  text-align: center;
  background: linear-gradient(135deg, #ede7f6 0%, #d1c4e9 100%);
  color: #3d246c;
  border-radius: 10px;
  min-height: 100vh;
  box-shadow: 0 4px 10px rgba(61, 36, 108, 0.08);
}

header {
  display: flex;
  align-items: center;
  justify-content: center;
  border-bottom: 2px solid #b39ddb;
  padding-bottom: 10px;
  background: transparent;
  position: relative;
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
.back-icon {
  cursor: pointer;
  font-size: 24px;
  color: #7c4dff;
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  padding: 8px;
  border-radius: 50%;
  transition: background 0.2s;
}
.back-icon:hover {
  background: #ede7f6;
}

h1 {
  flex-grow: 1;
  margin: 0;
  font-size: 2em;
  text-align: center;
  color: #3d246c;
}

main {
  margin-top: 20px;
}

section {
  text-align: left;
  max-width: 800px;
  margin: 0 auto 24px auto;
  background: #fff;
  padding: 24px 20px;
  border-radius: 12px;
  color: #3d246c;
  box-shadow: 0 2px 8px rgba(124, 77, 255, 0.04);
}

h2 {
  color: #7c4dff;
  margin-top: 0;
}

p {
  margin: 10px 0;
  line-height: 1.6;
}

ul {
  list-style-type: disc;
  padding-left: 20px;
  text-align: left;
}

li {
  margin: 5px 0;
  font-size: 1em;
}

.material-symbols-outlined {
  font-size: 28px;
  color: #7c4dff;
}

strong {
  font-weight: bold;
  color: #7c4dff;
}

@media screen and (max-width: 768px) {
  header {
    font-size: 14px;
    gap: 10px;
  }
  h1 {
    font-size: 1.5em;
  }
  .material-symbols-outlined {
    font-size: 25px;
  }
  section {
    padding: 16px 8px;
  }
}

@media screen and (max-width: 480px) {
  h1 {
    font-size: 1.2em;
  }
  .material-symbols-outlined {
    font-size: 20px;
  }
  section {
    padding: 10px 2px;
  }
}
</style>