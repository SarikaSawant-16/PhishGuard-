const questions = [
  ["https://www.google.com", "real", "This is Google's own domain."],
  ["http://paypal-account-verify.example.com/login", "fake", "The domain is example.com, not PayPal, and there is no HTTPS."],
  ["https://github.com/login", "real", "This is GitHub's own domain."],
  ["https://google.com@evil.example.com", "fake", "Everything before @ is ignored. You would go to evil.example.com."],
  ["https://amaz0n-offers.example/free-gift", "fake", "Zero replaces the letter o, and it promises a free gift."],
  ["https://en.wikipedia.org/wiki/Phishing", "real", "en is a subdomain of wikipedia.org."]
];
const $ = id => document.getElementById(id);
const answers = document.querySelectorAll("[data-a]");
let i = 0, score = 0;

function show() {
  $("count").textContent = `Question ${i + 1} of ${questions.length}`;
  $("q").textContent = questions[i][0];
  $("feedback").textContent = "";
  $("next").hidden = true;
  answers.forEach(b => b.disabled = false);
}

answers.forEach(b => b.addEventListener("click", () => {
  const right = b.dataset.a === questions[i][1];
  if (right) score++;
  $("feedback").textContent = (right ? "Correct. " : "Not quite. ") + questions[i][2];
  answers.forEach(x => x.disabled = true);
  $("next").textContent = i === questions.length - 1 ? "See score" : "Next";
  $("next").hidden = false;
}));

$("next").addEventListener("click", () => {
  if (i === questions.length) { i = 0; score = 0; answers.forEach(b => b.parentElement.hidden = false); $("q").hidden = false; show(); return; }
  i++;
  if (i < questions.length) return show();
  $("count").textContent = "";
  $("q").hidden = true;
  answers.forEach(b => b.parentElement.hidden = true);
  $("feedback").textContent = `You scored ${score} out of ${questions.length}.`;
  $("next").textContent = "Try again";
});

show();
