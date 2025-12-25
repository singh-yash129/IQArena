<template>
  <div class="quiz">
    <div class="block">
      <div id="box">
        <h1>Welcome, Admin!</h1>
        <p>Hello, Admin! It's time to challenge the mind with some exciting quizzes. Engage users with thought-provoking questions that test their knowledge and creativity. Add a mix of fun, logic, and skill-based quizzes to keep things interesting. Make sure to include different difficulty levels to suit all participants. Let’s make learning and testing knowledge an enjoyable experience. Start adding quizzes now!</p>
        <details>
          <summary>Why Quizzes?</summary>
          <p>
            Quizzes help sharpen thinking skills, improve memory, and make
            learning fun. They challenge the mind and encourage curiosity.
          </p>
        </details>

        <details>
          <summary>What to Expect?</summary>
          <p>
            Expect a mix of logic puzzles, general knowledge, and skill-based
            challenges. The difficulty level varies to suit all participants.
          </p>
        </details>

        <details>
          <summary>Ready to Start?</summary>
          <p>
            Let’s begin! Add quizzes now and create an interactive learning
            experience.
          </p>
        </details>
      </div>
      <button type="button" @click="$router.push('/admin-panel/Dashboard/QuizBais')"><i class="fa-solid fa-add"></i>Add Quiz</button>
    </div>
  </div>
</template>

<script>
export default {
  name: "GenerateQuiz",


};
</script>
<style scoped>
        summary {
            font-weight: bold;
            cursor: pointer;
        }
        details {
            margin-bottom: 10px;
            padding: 10px;
            background-color: #ffffff;
            border-radius: 5px;
        }
        #box{
            max-width: 800px;
        }
        .block{
            display: flex;
            align-items: center;
            flex-direction: column;
            gap: 20px;
            width: 100%;
        }
        .quiz{
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 100px;
        }
        .block button{
            border: none;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            gap: 10px;
            width: 400px;
            height: 20px;
            background-color: blueviolet;
            color: white;
            font-weight: bold;
            cursor: pointer;
            border-radius: 20px;
        }
        .block button:hover{
            background-color: rgb(122, 10, 226);
        }
</style>
