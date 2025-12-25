<template>
  <div class="home">
    <div class="overlay"></div>
    <div class="header glass">
      <div id="logo">
        <img :src="logo" alt="IQArena Logo" />
        <h1>IQArena</h1>
      </div>
      <div id="links" :class="{ 'mobile-menu': isMobileMenuOpen }">
        <router-link to="/login"><span class="material-symbols-outlined">login</span>Login</router-link>
        <router-link to="/about"><span class="material-symbols-outlined">info</span>About</router-link>
        <router-link to="/privacy"><span class="material-symbols-outlined">security</span>Privacy</router-link>
        <router-link to="/user/commonIssues"><span class="material-symbols-outlined">connect_without_contact</span>Contact</router-link>
      </div>
      <button class="menu-toggle" @click="toggleMobileMenu">
        <span class="material-symbols-outlined">menu</span>
      </button>
    </div>
    <div class="containeeeer">
      <div id="part1" class="glass">
        <div v-html="displayedText" id="tex"></div>
        <div id="btn">
          <button class="neon-btn">
            <span class="material-symbols-outlined">arrow_forward</span>Learn More
          </button>
          <button class="neon-btn alt">
            <span class="material-symbols-outlined">question_answer</span>Faqs
          </button>
        </div>
      </div>
      <div id="part2">
        <div class="avatar-glow">
          <img :src="logo" alt="Your Image" />
        </div>
        <div class="floating-icons">
          <span class="material-symbols-outlined">emoji_events</span>
          <span class="material-symbols-outlined">psychology</span>
          <span class="material-symbols-outlined">school</span>
          <span class="material-symbols-outlined">star</span>
        </div>
      </div>
    </div>
    <div>
      <footer class="glass-footer">&copy;2024 IQArena. All rights reserved!</footer>
    </div>
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Moo+Lah+Lah&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');


.home {
  min-height: 100vh;
  position: relative;
  font-family: 'Roboto', sans-serif;
  overflow-x: hidden;
  background: linear-gradient(135deg, #a18cd1 0%, #fbc2eb 100%);
}

.overlay {
  position: fixed;
  z-index: 0;
  top: 0; left: 0; right: 0; bottom: 0;
  background: linear-gradient(135deg, rgba(124,58,237,0.15) 0%, rgba(255,255,255,0.7) 100%);
  pointer-events: none;
}

.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 18px 30px;
  position: relative;
  z-index: 2;
  border-radius: 20px;
  margin: 24px 32px 0 32px;
  box-shadow: 0 8px 32px 0 rgba(124, 58, 237, 0.13);
}

.glass {
  background: var(--glass-bg);
  box-shadow: 0 8px 32px 0 rgba(124, 58, 237, 0.13);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border-radius: 20px;
  border: 1px solid var(--glass-border);
  border-bottom: 2px solid purple
}

#logo {
  display: flex;
  align-items: center;
  gap: 16px;
}

#logo img {
  width: 90px;
  height: 90px;
  border-radius: 50%;
  border: 3px solid var(--primary);
  box-shadow: 0 0 24px var(--primary-light), 0 0 48px var(--primary);
  background: var(--white);
}

#logo h1 {
  font-family: "Moo Lah Lah", "Orbitron", serif;
  color: var(--primary);
  font-style: oblique;
  font-size: 48px;
  letter-spacing: 2px;
  text-shadow: 0 2px 8px var(--primary-light), 0 0 2px var(--white);
}

#links {
  display: flex;
  gap: 28px;
}

#links a {
  text-decoration: none;
  font-size: 20px;
  padding: 12px ;
  color: var(--white);
  border-radius: 12px;
  font-weight: bold;
  border: 1px solid purple;
  background: linear-gradient(90deg, var(--primary) 0%, var(--primary-light) 100%);
  box-shadow: 0 2px 8px var(--primary-light);
  transition: background 0.3s, color 0.3s, transform 0.2s;
  display: flex;
  align-items: center;
  gap: 8px;
}

#links a:hover {
  background: linear-gradient(90deg, var(--white) 0%, var(--primary) 100%);
  color: var(--primary);
  transform: scale(1.08);
}

.menu-toggle {
  display: none;
  background: none;
  border: none;
  cursor: pointer;
  font-size: 32px;
  color: var(--primary);
  z-index: 10;
}

.containeeeer {
  display: flex;
  align-items: stretch;
  justify-content: space-around;
  padding: 40px 0 0 0;
  flex-wrap: wrap;
  z-index: 2;
  position: relative;
}

#part1 {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  text-align: left;
  width: 650px;
  padding: 36px 32px;
  color: var(--primary-dark);
  min-height: 420px;
  box-shadow: 0 4px 32px 0 var(--primary-light);
  border: 2px solid var(--primary-light);
  position: relative;
  background: var(--white);
}

#tex {
  font-size: 1.25rem;
  line-height: 1.7;
  min-height: 312.68px;
  margin-bottom: 32px;
  font-family: 'Roboto', sans-serif;
  color: var(--primary-dark);
  text-shadow: 0 1px 8px #bda4f7;
}

#part1 h2 {
  font-family: 'Orbitron', 'Moo Lah Lah', serif;
  color: var(--primary);
  font-size: 2.2rem;
  margin-bottom: 12px;
  letter-spacing: 1px;
  text-shadow: 0 2px 8px lightgrey, 0 0 2px white;
}

#btn {
  display: flex;
  gap: 24px;
  margin-top: 16px;
}

.neon-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 28px;
  border-radius: 14px;
  border: 1px solid purple;
  background: linear-gradient(90deg, rgb(218, 192, 251), rgb(218, 192, 251));
  color: white;
  font-weight: bold;
  font-size: 1.1rem;
  border: 1px solid darkpurple;
  box-shadow: 0 0 16px lightpurple, 0 0 32px purple;
  cursor: pointer;
  transition: background 0.3s, color 0.3s, box-shadow 0.3s, transform 0.2s;
 color: black;
  position: relative;
  z-index: 1;
}

.neon-btn.alt {
  background: linear-gradient(90deg, lightpurple 0%, purple 100%);
  box-shadow: 0 0 16px purple, 0 0 32px lightpurple;
}

.neon-btn:hover {
  background: rgb(234, 127, 233);
  color: darkpurple;
  box-shadow: 0 0 32px purple, 0 0 64px lightpurple;
  transform: scale(1.07);
}

#part2 {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-width: 350px;
  margin: 32px 0;
  position: relative;
}

.avatar-glow {
  border-radius: 30%;
  padding: 16px;
  background: rgba(124,58,237,0.08);
  box-shadow: 0 0 48px var(--primary-light), 0 0 96px var(--primary);
  display: flex;
  align-items: center;
  justify-content: center;
  border-bottom: 2px solid purple;
  border-top: 2px solid purple;
  transition: box-shadow 0.3s, transform 0.3s;  
}

#part2 img {
  max-width: 320px;
  height: auto;
  border-radius: 50%;
  border: 4px solid var(--white);
  box-shadow: 0 0 32px var(--primary-light), 0 0 64px var(--primary);
  padding: 8px;
  background: var(--white);
  transition: transform 0.3s, box-shadow 0.3s;
}

#part2 img:hover {
  transform: scale(1.07) rotate(-2deg);
  box-shadow: 0 0 48px var(--primary), 0 0 96px var(--primary-light);
}

.floating-icons {
  display: flex;
  gap: 18px;
  margin-top: 32px;
  font-size: 2.5rem;
  color: var(--primary);
  animation: floatIcons 3s infinite alternate;
}

.floating-icons span {
  filter: drop-shadow(0 0 8px var(--primary-light));
  transition: color 0.3s, transform 0.3s;
}

.floating-icons span:hover {
  color: var(--primary-dark);
  transform: scale(1.2) rotate(-10deg);
}

@keyframes floatIcons {
  0% { transform: translateY(0);}
  100% { transform: translateY(-12px);}
}

footer {
  margin: 32px auto 18px auto;
  text-align: center;
  color: #7f00ff;
  font-size: 1.1rem;
  padding: 12px 0;
  width: 90%;
  max-width: 1100px;
  background: rgba(255,255,255,0.18);
  border-radius: 18px;
}

@media screen and (max-width: 1024px) {
  .containeeeer {
    flex-direction: column-reverse;
    align-items: center;
    text-align: center;
    padding: 24px 0 0 0;
  }
  #part1 {
    width: 95%;
    min-width: 0;
    text-align: left;
    padding: 24px 12px;
  }
  #part2 img {
    max-width: 220px;
  }
}

@media screen and (max-width: 768px) {
  .header {
    padding: 10px 10px;
    margin: 12px 8px 0 8px;
  }
  #logo h1 {
    font-size: 32px;
  }
  #logo img {
    width: 60px;
    height: 60px;
  }
  #links {
    display: none;
    flex-direction: column;
    position: absolute;
    top: 60px;
    right: 10px;
    background: var(--primary-dark);
    padding: 18px;
    border-radius: 14px;
    width: 180px;
    z-index: 20;
  }
  #links.mobile-menu {
    display: flex;
  }
  .menu-toggle {
    display: block;
  }
  .containeeeer {
    flex-direction: column-reverse;
    text-align: left;
    padding: 0;
  }
  #part1 {
    width: 100%;
    font-size: 1rem;
    padding: 18px 6px;
  }
  #part2 img {
    max-width: 120px;
  }
  .floating-icons {
    font-size: 1.5rem;
    margin-top: 18px;
  }
  footer.glass-footer {
    font-size: 0.95rem;
    padding: 10px 0;
    margin-top: 10px;
  }
}

@media screen and (max-width: 480px) {
  #logo h1 {
    font-size: 22px;
  }
  .header {
    flex-direction: row;
    justify-content: space-between;
    padding: 6px 2px;
    margin: 6px 2px 0 2px;
  }
  #links {
    width: 100%;
    top: 50px;
    right: 0;
    text-align: center;
  }
  #btn {
    flex-direction: column;
    gap: 10px;
  }
  #btn button {
    width: 100%;
    font-size: 1rem;
    padding: 10px 0;
  }
  #part2 img {
    width: 80px;
    height: 80px;
  }
}
</style>

<script>
import logo from '@/assets/logo.png';

export default {
  name: 'Home',
  data() {
    return {
      logo,
      isMobileMenuOpen: false,
      fullText: `
        <h2>IQArena: Your Ultimate Trivia Companion!</h2>
        <p>Are you ready to put your knowledge to the test and challenge your mind? With <strong>IQArena</strong>, you'll embark on an exciting trivia journey that will sharpen your skills and expand your horizons. Whether you're a history buff, a science enthusiast, or a pop culture expert, there's something for everyone!</p>
        <p>Join the IQArena community today and start your adventure in the world of trivia. It's not just a game; it's a way to learn, grow, and have fun!</p>
      `,
      displayedText: "",
      typingSpeed: 30,
      index: 0,
    };
  },

  mounted() {
    this.typeText();
    document.body.style.background = 'var(--accent)';
    document.body.style.backgroundSize = '';
    document.body.style.backgroundRepeat = '';
  },

  methods: {
    toggleMobileMenu() {
      this.isMobileMenuOpen = !this.isMobileMenuOpen;
    },
    typeText() {
      if (this.index < this.fullText.length) {
        this.displayedText += this.fullText.charAt(this.index);
        this.index++;
        setTimeout(this.typeText, this.typingSpeed);
      }
    },
  },
};
</script>
