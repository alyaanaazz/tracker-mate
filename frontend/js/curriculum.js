const modalCurriculum = document.getElementById("modal-curriculum");
const modalQuiz = document.getElementById("modal-quiz");
const btnChangeTopic = document.getElementById("btn-change-topic");
const btnCurriculumModal = document.getElementById("btn-curriculum-modal");
const btnQuickQuiz = document.getElementById("btn-quick-quiz");

const closeCurriculumModalBtn = document.getElementById("close-modal-curriculum");
const closeQuizModalBtn = document.getElementById("close-modal-quiz");

const topicsContainer = document.getElementById("topics-list-container");

let currentQuizData = null;

// Modal Toggles
function openModal(modal) {
    modal.classList.add("active");
}

function closeModal(modal) {
    modal.classList.remove("active");
}

btnChangeTopic.addEventListener("click", () => {
    loadTopicsList();
    openModal(modalCurriculum);
});

btnCurriculumModal.addEventListener("click", () => {
    loadTopicsList();
    openModal(modalCurriculum);
});

closeCurriculumModalBtn.addEventListener("click", () => closeModal(modalCurriculum));
closeQuizModalBtn.addEventListener("click", () => closeModal(modalQuiz));

// Load Topics from API
async function loadTopicsList() {
    topicsContainer.innerHTML = "<p>Loading silabus...</p>";
    try {
        const res = await fetch(`${API_BASE}/curriculum/topics`);
        if (res.ok) {
            const data = await res.json();
            renderTopics(data.curriculum);
        }
    } catch (err) {
        topicsContainer.innerHTML = "<p>Gagal memuat topik.</p>";
    }
}

function renderTopics(topics) {
    topicsContainer.innerHTML = "";
    topics.forEach(t => {
        const card = document.createElement("div");
        card.className = "topic-item-card";
        card.innerHTML = `
            <div>
                <strong style="color: var(--text-main); font-size: 14px;">${t.title}</strong>
                <p style="font-size: 11px; color: var(--text-muted);">${t.description}</p>
                <small style="color: var(--accent-purple); font-size: 10px;">Level: ${t.level}</small>
            </div>
            <button class="btn-text" onclick="selectTopic('${t.title}')">Pilih <i class="fa-solid fa-chevron-right"></i></button>
        `;
        topicsContainer.appendChild(card);
    });
}

async function selectTopic(topicTitle) {
    try {
        const res = await fetch(`${API_BASE}/curriculum/update-topic`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                session_id: CURRENT_SESSION_ID,
                topic: topicTitle
            })
        });

        if (res.ok) {
            updateMetricsUI(undefined, undefined, topicTitle);
            closeModal(modalCurriculum);
            appendMessage("assistant", `🎯 Topik belajarmu telah diperbarui ke **${topicTitle}**. Mari kita mulai membahasnya! Silakan tanyakan apapun atau minta kuis singkat.`);
        }
    } catch (err) {
        console.error("Select topic error:", err);
    }
}

// Quick Quiz Modal Handler
btnQuickQuiz.addEventListener("click", async () => {
    openModal(modalQuiz);
    document.getElementById("quiz-question-text").innerText = "⏳ Guru AI sedang membuat soal kuis untukmu...";
    document.getElementById("quiz-options-container").innerHTML = "";
    document.getElementById("quiz-feedback-box").classList.add("hidden");

    try {
        const res = await fetch(`${API_BASE}/curriculum/quiz/${CURRENT_SESSION_ID}`);
        if (res.ok) {
            const data = await res.json();
            currentQuizData = data.quiz;
            document.getElementById("quiz-topic-label").innerText = data.topic;
            renderQuiz(data.quiz);
        }
    } catch (err) {
        document.getElementById("quiz-question-text").innerText = "Gagal memuat kuis.";
    }
});

function renderQuiz(quiz) {
    document.getElementById("quiz-question-text").innerText = quiz.question;
    const optsContainer = document.getElementById("quiz-options-container");
    optsContainer.innerHTML = "";

    quiz.options.forEach((opt, idx) => {
        const btn = document.createElement("button");
        btn.className = "quiz-opt-btn";
        btn.innerText = `${String.fromCharCode(65 + idx)}. ${opt}`;
        btn.onclick = () => submitQuizAnswer(idx, quiz.correct_index, quiz.explanation);
        optsContainer.appendChild(btn);
    });
}

async function submitQuizAnswer(selectedIdx, correctIdx, explanation) {
    const feedbackBox = document.getElementById("quiz-feedback-box");
    const feedbackText = document.getElementById("quiz-feedback-text");
    const explanationText = document.getElementById("quiz-explanation-text");

    // Disable all option buttons
    document.querySelectorAll(".quiz-opt-btn").forEach(b => b.disabled = true);

    try {
        const res = await fetch(`${API_BASE}/curriculum/quiz/submit`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                session_id: CURRENT_SESSION_ID,
                selected_option_index: selectedIdx,
                correct_option_index: correctIdx
            })
        });

        if (res.ok) {
            const data = await res.json();
            updateMetricsUI(data.total_xp);
            feedbackBox.classList.remove("hidden");
            feedbackText.innerText = data.feedback;
            explanationText.innerText = `💡 Penjelasan: ${explanation}`;

            if (data.is_correct) {
                feedbackBox.style.borderColor = "var(--accent-green)";
                feedbackBox.style.color = "var(--accent-green)";
            } else {
                feedbackBox.style.borderColor = "var(--accent-pink)";
                feedbackBox.style.color = "var(--accent-pink)";
            }
        }
    } catch (err) {
        console.error("Quiz submission error:", err);
    }
}
