function analyzeNumber() {
  const input = document.getElementById("numberInput").value;
  console.log(input)

  if (input === "") {
    alert("Please enter a number");
    return;
  }

  const num = parseInt(input);
  const str = input.toString();
  const resultDiv = document.getElementById("result");

  resultDiv.innerHTML = `
        <p>Prime: ${isPrime(num)}</p>
        <p>Palindrome: ${isPalindrome(str)}</p>
        <p>Perfect Number: ${isPerfect(num)}</p>
        <p>Total Digits: ${str.length}</p>
        <p>Odd Digits: ${countOddDigits(str)}</p>
        <p>Even Digits: ${countEvenDigits(str)}</p>
        <p>Sum of Digits: ${sumDigits(str)}</p>
    `;
}



function isPrime(n) {
  if (n <= 1) return "No";
  for (let i = 2; i <= Math.sqrt(n); i++) {
    if (n % i === 0){
        return "No"
    };
  }
  return "Yes";
}



function isPalindrome(str) {
  return str === str.split("").reverse().join("") ? "Yes" : "No";
}



function isPerfect(n) {
  if (n <= 1) return "No";
  let sum = 0;
  for (let i = 1; i <= n / 2; i++) {
    if (n % i === 0) sum += i;
  }
  return sum === n ? "Yes" : "No";
}


// need to do parse int
function countOddDigits(str) {
  let count = 0;
  for (let digit of str) {
    if (parseInt(digit) % 2 !== 0) count++;
  }
  return count;
}

function countEvenDigits(str) {
  let count = 0;

  for (let digit of str) {
    if (parseInt(digit) % 2 === 0) count++;
  }
  return count;
}

function sumDigits(str) {
  let sum = 0;
  for (let digit of str) {
    sum += parseInt(digit);
  }
  return sum;
}
