// DOM Elements
const startBtn = document.getElementById('startBtn');
const quizForm = document.getElementById('quizForm');
const nameInput = document.getElementById('name');
const nameSection = document.getElementById('nameSection');
const thankYou = document.getElementById('thankYou');

let studentName = "";

// Start Quiz
startBtn.addEventListener('click', () => {
  const name = nameInput.value.trim();
  if (!name) {
    alert("Please enter your name to start the quiz.");
    return;
  }

  studentName = name;
  nameSection.style.display = "none";
  quizForm.style.display = "block";
});

// Submit Quiz
quizForm.addEventListener('submit', (e) => {
  e.preventDefault();

  const answers = {
    q1: quizForm.q1.value || "No Answer",
    q2: quizForm.q2.value || "No Answer",
    q3: quizForm.q3.value || "No Answer",
    q4: quizForm.q4.value || "No Answer"
  };

  fetch('/submit', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name: studentName, answers: answers })
  })
  .then(res => res.json())
  .then(data => {
    quizForm.style.display = "none";
    thankYou.style.display = "block";
  })
  .catch(err => {
    console.error(err);
    alert("Error saving your answers.");
  });
});
