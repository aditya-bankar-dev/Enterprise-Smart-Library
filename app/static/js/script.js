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

        if (!response.ok) throw new Error("Unable to load books");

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
                <p>Book ID: ${escapeHTML(book.id || book.book_id || "N/A")}</p>
                <p>Author: ${escapeHTML(book.author || "N/A")}</p>
                <p>Status: ${escapeHTML(book.status || "Available")}</p>
            </div>
        `).join("");

    } catch (error) {
        bookList.textContent = error.message;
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

async function borrowBook(event) {
    event.preventDefault();

    const userId = document.getElementById("borrowUserId").value.trim();
    const bookId = document.getElementById("borrowBookId").value.trim();
    const message = document.getElementById("borrowMessage");

    message.textContent = "Processing...";

    try {
        const response = await fetch(`${API_URL}/borrow`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                user_id: userId,
                book_id: bookId
            })
        });

        const data = await response.json();

        if (!response.ok) throw new Error(data.error || "Borrow failed");

        message.textContent =
            `Success! Loan ID: ${data.loan_id}, Status: ${data.status}`;

        document.getElementById("borrowForm").reset();

        loadBooks();

    } catch (error) {
        message.textContent = `Error: ${error.message}`;
    }
}

async function returnBook(event) {
    event.preventDefault();

    const loanId = document.getElementById("returnLoanId").value.trim();
    const message = document.getElementById("returnMessage");

    message.textContent = "Processing...";

    try {
        const response = await fetch(`${API_URL}/return`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                loan_id: loanId
            })
        });

        const data = await response.json();

        if (!response.ok) throw new Error(data.error || "Return failed");

        message.textContent =
            `Success! Loan ID: ${data.loan_id}, Status: ${data.status}`;

        document.getElementById("returnForm").reset();

        loadBooks();

    } catch (error) {
        message.textContent = `Error: ${error.message}`;
    }
}

async function loadHistory() {
    const userId = document.getElementById("historyUserId").value.trim();
    const historyList = document.getElementById("historyList");

    if (!userId) {
        historyList.textContent = "Please enter User ID.";
        return;
    }

    historyList.textContent = "Loading history...";

    try {
        const response = await fetch(
            `${API_URL}/borrow/history?user_id=${encodeURIComponent(userId)}`
        );

        const data = await response.json();

        if (!response.ok) throw new Error(data.error || "History not found");

        if (data.history.length === 0) {
            historyList.textContent = "No borrow history found.";
            return;
        }

        historyList.innerHTML = data.history.map(item => `
            <div class="book">
                <p>Loan ID: ${escapeHTML(item.loan_id)}</p>
                <p>Book ID: ${escapeHTML(item.book_id)}</p>
                <p>Status: ${escapeHTML(item.status)}</p>
                <p>Borrowed At: ${escapeHTML(item.borrowed_at)}</p>
                <p>Returned At: ${escapeHTML(item.returned_at || "Not returned")}</p>
            </div>
        `).join("");

    } catch (error) {
        historyList.textContent = error.message;
    }
}

document.addEventListener("DOMContentLoaded", () => {
    loadBooks();
    checkHealth();

    document.getElementById("searchInput").addEventListener("keydown", event => {
        if (event.key === "Enter") loadBooks();
    });

    document.getElementById("borrowForm").addEventListener("submit", borrowBook);
    document.getElementById("returnForm").addEventListener("submit", returnBook);
});
