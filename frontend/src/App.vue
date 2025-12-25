<template>  <div id="app">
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
      <!-- Asteroids -->

    </div>
    <div v-else>
      <router-view></router-view>
    </div>
  </div>
</template>

<script>
import logo from "@/assets/logo.png";
export default {
  data() {
    return {
      logo: logo,
      loading: true,
      asteroids: []
    };
  },
  mounted() {
    
    const timeout = setTimeout(() => {
      this.loading = false;
    }, 7000);

 
    window.onload = () => {
      clearTimeout(timeout);
      this.loading = false;
    };

    
  },
};
</script>
<style>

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

</style>
