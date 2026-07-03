import { useState } from "react";

const emptyForm = {
  title: "",
  author: "",
  description: "",
  total_copies: 1,
  published_year: "",
};

export default function BookForm({ onSubmit }) {
  const [form, setForm] = useState(emptyForm);

  const handleChange = (event) => {
    const { name, value } = event.target;
    setForm((current) => ({
      ...current,
      [name]: name === "total_copies" || name === "published_year" ? Number(value) : value,
    }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    onSubmit({
      title: form.title,
      author: form.author,
      description: form.description,
      total_copies: Number(form.total_copies) || 1,
      published_year: form.published_year || undefined,
    });
    setForm(emptyForm);
  };

  return (
    <section className="book-form">
      <h2>Add a Book</h2>
      <form onSubmit={handleSubmit}>
        <label htmlFor="title">Title</label>
        <input id="title" name="title" value={form.title} onChange={handleChange} required />

        <label htmlFor="author">Author</label>
        <input id="author" name="author" value={form.author} onChange={handleChange} required />

        <label htmlFor="description">Description</label>
        <textarea id="description" name="description" value={form.description} onChange={handleChange} rows={3} />

        <label htmlFor="total_copies">Total Copies</label>
        <input
          id="total_copies"
          name="total_copies"
          type="number"
          min="1"
          value={form.total_copies}
          onChange={handleChange}
          required
        />

        <label htmlFor="published_year">Published Year</label>
        <input id="published_year" name="published_year" value={form.published_year} onChange={handleChange} />

        <button type="submit">Save book</button>
      </form>
    </section>
  );
}
