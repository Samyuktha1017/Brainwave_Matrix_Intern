
-- Library Management Schema
CREATE TABLE authors (id SERIAL PRIMARY KEY, name TEXT);
CREATE TABLE books (id SERIAL PRIMARY KEY, title TEXT, author_id INTEGER REFERENCES authors(id), isbn TEXT, copies INTEGER);
CREATE TABLE members (id SERIAL PRIMARY KEY, name TEXT, email TEXT);
CREATE TABLE loans (id SERIAL PRIMARY KEY, book_id INTEGER REFERENCES books(id), member_id INTEGER REFERENCES members(id), loan_date DATE, return_date DATE);
