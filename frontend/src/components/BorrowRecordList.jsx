export default function BorrowRecordList({ records, onReturn }) {
  return (
    <section>
      <h2>Borrowing History</h2>
      <table className="borrow-table">
        <thead>
          <tr>
            <th>Borrow ID</th>
            <th>Book ID</th>
            <th>Member</th>
            <th>Status</th>
            <th>Borrowed At</th>
            <th>Returned At</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          {records.map((record) => (
            <tr key={record.id}>
              <td>{record.id}</td>
              <td>{record.book_id}</td>
              <td>{record.username}</td>
              <td>{record.status}</td>
              <td>{new Date(record.borrow_date).toLocaleString()}</td>
              <td>{record.return_date ? new Date(record.return_date).toLocaleString() : "—"}</td>
              <td>
                {record.status === "borrowed" ? (
                  <button onClick={() => onReturn(record.id)}>Return</button>
                ) : (
                  "—"
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
