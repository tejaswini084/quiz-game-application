const questions=[

{
type:"single",
question:"1. Which language is used for AI?",
options:["Python","HTML","CSS","Excel"],
answer:"Python"
},

{
type:"multi",
question:"2. Select Programming Languages",
options:["Python","Java","HTML","C++"],
answer:["Python","Java","C++"]
},

{
type:"fill",
question:"3. Father of Computer?",
answer:"Charles Babbage"
},

{
type:"single",
question:"4. Which company developed Windows?",
options:["Apple","Google","Microsoft","IBM"],
answer:"Microsoft"
},

{
type:"multi",
question:"5. Select Operating Systems",
options:["Windows","Linux","Oracle","macOS"],
answer:["Windows","Linux","macOS"]
},

{
type:"fill",
question:"6. CPU stands for?",
answer:"Central Processing Unit"
}

];

let current=0;
let score=0;

const quiz=document.getElementById("quiz");
const next=document.getElementById("nextBtn");

function loadQuestion(){

const q=questions[current];

let html=`<div class="question">${q.question}</div>`;

if(q.type==="single"){

q.options.forEach(op=>{

html+=`
<div class="option">
<input type="radio" name="answer" value="${op}">
${op}
</div>
`;

});

}

else if(q.type==="multi"){

q.options.forEach(op=>{

html+=`
<div class="option">
<input type="checkbox" value="${op}">
${op}
</div>
`;

});

}

else{

html+=`
<input type="text" id="fillAnswer" placeholder="Type your answer">
`;

}

quiz.innerHTML=html;

}

function checkAnswer(){

const q=questions[current];

let correct=false;

if(q.type==="single"){

const ans=document.querySelector('input[name="answer"]:checked');

if(ans && ans.value===q.answer)
correct=true;

}

else if(q.type==="multi"){

const checked=[...document.querySelectorAll('input[type="checkbox"]:checked')].map(x=>x.value);

checked.sort();

let answer=[...q.answer].sort();

correct=JSON.stringify(checked)===JSON.stringify(answer);

}

else{

const txt=document.getElementById("fillAnswer").value.trim().toLowerCase();

correct=txt===q.answer.toLowerCase();

}

if(correct)
score++;

current++;

if(current<questions.length){

loadQuestion();

}
else{

document.getElementById("result").innerHTML=`
Quiz Completed<br><br>

Score : ${score}/${questions.length}<br>

Percentage : ${(score/questions.length*100).toFixed(2)}%
`;

quiz.innerHTML="";

next.style.display="none";

}

}

next.onclick=checkAnswer;

loadQuestion();