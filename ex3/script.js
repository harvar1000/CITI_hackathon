// Task 1: Emotion-Based Smiley
function updateSmiley() {
    let emotion = document.getElementById("emotionInput").value.toLowerCase();
    let smiley = document.getElementById("smiley");

    let faces = {
        "happy": "😊",
        "sad": "😢",
        "angry": "😠",
        "surprised": "😲"
    };

    smiley.innerHTML = faces[emotion] || "🙂";
    smiley.style.transform = "scale(1.2)";
    setTimeout(() => smiley.style.transform = "scale(1)", 500);
}

// Task 2: Canvas Drawing
const canvas = document.getElementById("drawingCanvas");
const ctx = canvas.getContext("2d");
canvas.width = 300;
canvas.height = 300;
let painting = false;

canvas.addEventListener("mousedown", () => painting = true);
canvas.addEventListener("mouseup", () => painting = false);
canvas.addEventListener("mousemove", draw);

function draw(event) {
    if (!painting) return;
    ctx.fillStyle = document.getElementById("colorPicker").value;
    ctx.fillRect(event.offsetX, event.offsetY, 5, 5);
}

// Task 3: Two-Player Bingo
let player1Board, player2Board;

function generateBingoBoard() {
    let numbers = Array.from({length: 25}, (_, i) => i + 1).sort(() => Math.random() - 0.5);
    let table = document.createElement("table");

    for (let i = 0; i < 5; i++) {
        let row = table.insertRow();
        for (let j = 0; j < 5; j++) {
            let cell = row.insertCell();
            cell.textContent = numbers[i * 5 + j];
            cell.dataset.value = numbers[i * 5 + j];
        }
    }
    return table;
}

function startBingo() {
    document.getElementById("bingoBoards").innerHTML = "<h3>Player 1</h3>";
    player1Board = generateBingoBoard();
    document.getElementById("bingoBoards").appendChild(player1Board);

    document.getElementById("bingoBoards").innerHTML += "<h3>Player 2</h3>";
    player2Board = generateBingoBoard();
    document.getElementById("bingoBoards").appendChild(player2Board);
}

function markBingo() {
    let number = document.getElementById("bingoNumber").value;
    if (!number) return;

    let cells = document.querySelectorAll("td");
    cells.forEach(cell => {
        if (cell.dataset.value === number) {
            cell.classList.add("marked");
        }
    });
}

function resetBingo() {
    document.getElementById("bingoBoards").innerHTML = "";
}
