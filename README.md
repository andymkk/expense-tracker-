# Expense Tracker API

A Flask REST API for tracking personal expenses. Users sign up, log in with session-based authentication, and manage their own expense records. No user can see or change another user's data.

Built to work with the sessions client from the lab's frontend repo.

## Installation

Requires Python 3.8.13+ and Pipenv.

```bash
pipenv install --dev
pipenv shell
flask db upgrade
python seed.py
```

`seed.py` clears the database, then creates the users `alice`, `brian` and `carol` (password `password123`), each with 15 expenses.

Set the `SECRET_KEY` environment variable for anything other than local development.

## Running

```bash
python app.py
```

The API runs on `http://localhost:5555`, which is the proxy address the frontend uses. To start the frontend, run `npm install && npm start` inside `client-with-sessions`.

## Endpoints

| Method | Endpoint | Description | Success |
|---|---|---|---|
| POST | `/signup` | Create an account (`username`, `password`, `password_confirmation`) and log in | 201 |
| POST | `/login` | Log in (`username`, `password`) | 200 |
| DELETE | `/logout` | Log out | 204 |
| GET | `/check_session` | Return the logged-in user | 200 |
| GET | `/expenses?page=1&per_page=10` | List your expenses, newest first (max 50 per page) | 200 |
| POST | `/expenses` | Create an expense | 201 |
| GET | `/expenses/<id>` | View one expense | 200 |
| PATCH | `/expenses/<id>` | Update any fields of an expense | 200 |
| DELETE | `/expenses/<id>` | Delete an expense | 204 |

An expense takes `title`, `amount` (greater than 0), `category` and an optional `spent_on` date (`YYYY-MM-DD`, defaults to today).

## Errors

Errors are returned as `{"errors": ["..."]}`.

- `401` not logged in, or wrong login details
- `404` the expense doesn't exist or belongs to someone else
- `422` invalid input

## Tests

```bash
pytest
```
