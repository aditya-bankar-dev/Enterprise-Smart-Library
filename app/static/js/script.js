const API_URL = "/api";

async function loadBooks() {
    const bookList = document.getElementById("bookList");
    const search = document.getElementById("searchInput").value.trim();

    bookList.innerHTML = "Loading books...";

    try {
        const url = search
            ? `${API_URL}/books?search=${encodeURIComponent(search)}`
            : `${API_URL}/books`;

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error("Unable to load books");
        }

        const data = await response.json();
        const books = data.books || [];

        document.getElementById("totalBooks").textContent = books.length;

        document.getElementById("availableBooks").textContent =
            books.filter(book =>
                book.available === true ||
                book.status === "AVAILABLE"
            ).length;

        if (books.length === 0) {
            bookList.innerHTML = "<p>No books found.</p>";
            return;
        }

        bookList.innerHTML = books.map(book => `
            <div class="book">
                <h3>${escapeHTML(book.title || book.name || "Untitled")}</h3>
                <p>Book ID: ${escapeHTML(book.id || "N/A")}</p>
                <p>Author: ${escapeHTML(book.author || "N/A")}</p>
                <p>Status: ${escapeHTML(book.status || (book.available ? "Available" : "Not available"))}</p>
            </div>
        `).join("");

    } catch (error) {
        bookList.innerHTML = "<p>Unable to load books. Please try again.</p>";
        console.error(error);
    }
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}

async function checkHealth() {
    try {
        const response = await fetch(`${API_URL}/health`);
        const data = await response.json();

        document.getElementById("status").textContent =
            data.status === "UP" ? "Online" : "Offline";
    } catch (error) {
        document.getElementById("status").textContent = "Offline";
    }
}

document.addEventListener("DOMContentLoaded", () => {
    loadBooks();
    checkHealth();

    document.getElementById("searchInput").addEventListener("keydown", event => {
        if (event.key === "Enter") {
            loadBooks();
        }
    });
});
