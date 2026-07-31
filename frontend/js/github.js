const btnCheckGithub = document.getElementById("btn-check-github");
const githubUserField = document.getElementById("github-user-input");
const githubRepoField = document.getElementById("github-repo-input");
const githubStatusText = document.getElementById("github-status-text");
const githubMsgText = document.getElementById("github-msg-text");

async function checkGitHubCommitsNow() {
    const username = githubUserField.value.trim() || "alyaanaazz";
    const repo = githubRepoField.value.trim() || "";

    githubStatusText.innerText = "Memeriksa GitHub API...";
    githubMsgText.innerText = `User: ${username}`;

    try {
        let query = `${API_BASE}/github/check?session_id=${CURRENT_SESSION_ID}&username=${encodeURIComponent(username)}`;
        if (repo) {
            query += `&repo=${encodeURIComponent(repo)}`;
        }

        const res = await fetch(query);
        if (res.ok) {
            const data = await res.json();
            const act = data.activity;
            if (act.has_committed_today) {
                githubStatusText.innerHTML = `✅ Commit Terdeteksi! Hari ini: <strong>${act.today_commit_count} commit</strong>`;
                githubMsgText.innerText = `Pesan: "${act.latest_message || 'Commit terbaru'}"`;
                if (data.xp_gained > 0) {
                    appendMessage("assistant", `🎉 **Luar biasa, ${username}!** Saya mendeteksi aktivitas commit GitHub kamu hari ini di repo \`${act.repo}\`! Poin kamu bertambah **+${data.xp_gained} XP**! Tetap konsisten! 🚀`);
                    loadInitialProgress(); // refresh XP
                }
            } else {
                githubStatusText.innerHTML = `⚠️ Belum ada commit hari ini`;
                githubMsgText.innerText = `Repo: ${act.repo || 'Belum dipilih'}`;
                appendMessage("assistant", `💡 **Ingatan Mentor:** Jangan lupa dorong setidaknya 1 commit ke GitHub hari ini untuk menjaga streak coding kamu, ya ${username}!`);
            }
        }
    } catch (err) {
        githubStatusText.innerText = "Gagal terhubung ke GitHub API";
        githubMsgText.innerText = "Periksa koneksi internet/token.";
    }
}

btnCheckGithub.addEventListener("click", checkGitHubCommitsNow);

// Auto-check GitHub status on startup
document.addEventListener("DOMContentLoaded", () => {
    setTimeout(() => {
        checkGitHubCommitsNow();
    }, 1500);
});
