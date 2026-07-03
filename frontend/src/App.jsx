import { useEffect, useMemo, useState } from "react";
import axios from "axios";
import BookForm from "./components/BookForm";
import BookList from "./components/BookList";
import BorrowRecordList from "./components/BorrowRecordList";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";
const client = axios.create({ baseURL: API_BASE, timeout: 5000 });

function App() {
  const [books, setBooks] = useState([]);
  const [records, setRecords] = useState([]);
  const [status, setStatus] = useState(null);

  const refreshData = async () => {
    try {
      const [booksResp, recordsResp] = await Promise.all([
        client.get("/books/"),
        client.get("/borrow-records"),
      ]);
      setBooks(booksResp.data || []);
      setRecords(recordsResp.data || []);
    } catch (error) {
      console.error(error);
      setStatus("Unable to reach the API. Check if FastAPI server is running.");
    }
  };

  useEffect(() => {
    refreshData();
  }, []);

  const handleBookCreate = async (payload) => {
    try {
      await client.post("/books/", payload);
      setStatus("Book added successfully.");
      refreshData();
    } catch (error) {
      console.error(error);
      setStatus("Failed to add book. Check input and API status.");
    }
  };

  const handleBorrow = async (book) => {
    const username = window.prompt("Enter your name or member ID to borrow this book:");
    if (!username) {
      return;
    }
    try {
      await client.post(`/books/${book.id}/borrow`, { username });
      setStatus(`Borrowed ${book.title}`);
      refreshData();
    } catch (error) {
      console.error(error);
      setStatus(error.response?.data?.detail || "Unable to borrow book right now.");
    }
  };

  const handleReturn = async (recordId) => {
    try {
      await client.post(`/borrow-records/${recordId}/return`);
      setStatus("Book returned successfully.");
      refreshData();
    } catch (error) {
      console.error(error);
      setStatus("Return failed. Make sure the record is valid.");
    }
  };

  const borrowedCount = useMemo(
    () => records.filter((record) => record.status === "borrowed").length,
    [records]
  );

  return (
    <div className="app-shell">
      <header>
        <h1>Library Management</h1>
        <p>Members: {records.length} borrow records · {borrowedCount} currently checked out</p>
      </header>
      {status && <div className="status-banner">{status}</div>}
      <main>
        <BookForm onSubmit={handleBookCreate} />
        <BookList books={books} onBorrow={handleBorrow} />
        <BorrowRecordList records={records} onReturn={handleReturn} />
      </main>
    </div>
  );
}

export default App;
