# RevoShop — Database & Flask/SQLAlchemy

This repository contains the PostgreSQL database schema, sample seed data, starter queries, schema diagram, and Flask/SQLAlchemy application layer for RevoShop.

## Prerequisites
- PostgreSQL installed locally with the `postgres` superuser password configured
- `pgAdmin` or `psql` available to run SQL commands
- Python 3 installed locally

## Local Setup & Loading Data (Checkpoint 1)
1. Create the `revoshop_db` database in pgAdmin (or via `psql`).
2. Run `schema.sql` to create the `users`, `categories`, `products`, `orders`, and `order_items` tables.
3. Run `seed.sql` to populate the tables with sample data.
4. Run `queries.sql` to test filtering, sorting, and limiting records.

## Flask & SQLAlchemy Setup (Checkpoint 2)
1. Create and activate a virtual environment:
   `python3 -m venv venv && source venv/bin/activate`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Configure `SQLALCHEMY_DATABASE_URI` pointing to `revoshop_db` (`postgresql://user:password@localhost:5432/revoshop_db`).
4. Apply migrations and run the app:
   `flask db upgrade && python3 app.py`

## Schema Diagram

![RevoShop ERD](docs/schema-erd.png)
