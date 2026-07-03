export default function BookList({ books, onBorrow }) {
  if (!books.length) {
    return <p>Loading catalog…</p>;
  }
  return (
    <section>
      <h2>Book Catalog</h2>
      <div className="book-grid">
        {books.map((book) => (
          <article className="book-card" key={book.id}>
            <h3>{book.title}</h3>
            <p className="muted">by {book.author}</p>
            <p>{book.description || "No description yet."}</p>
            <p>
              <strong>Copies:</strong> {book.available_copies} / {book.total_copies}
            </p>
            <button disabled={book.available_copies === 0} onClick={() => onBorrow(book)}>
              {book.available_copies === 0 ? "Out of stock" : "Borrow"}
            </button>
          </article>
        ))}
      </div>
    </section>
  );
}
