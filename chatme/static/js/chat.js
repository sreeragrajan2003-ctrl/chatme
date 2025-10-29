function chat(username) {
  // Hide welcome screen
  document.getElementById("welcomeScreen").classList.add("d-none");

  // Show chat screen
  const chatScreen = document.getElementById("chatScreen");
  chatScreen.classList.remove("d-none");

  // Set chat header name
  document.getElementById("chatWith").innerText = username;

  // Default messages
  const chatBox = document.getElementById("chatMessage");
  chatBox.innerHTML = `
    <div class="text-end mb-2">
      <span class="badge bg-primary p-2">Hi 👋</span>
    </div>
    <div class="text-start mb-2">
      <span class="badge bg-secondary p-2">Hello!</span>
    </div>
  `;
}
