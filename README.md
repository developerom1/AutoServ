# AutoServ - Agentic AI Customer Service System

AutoServ is an autonomous customer service system designed for an automobile service center. It acts like a call center agent, handling customer queries autonomously, registering them in a database, and automating workflows such as appointment booking and notifications.

## Features

- **Autonomous Query Handling**: Processes customer queries using a rule-based agent (demo version without external AI dependencies).
- **Customer Registration**: Automatically registers new customers or retrieves existing ones.
- **Appointment Booking**: Books service appointments based on query content.
- **Notifications**: Simulates sending confirmations (printed to console).
- **Web Interface**: Simple chat-like frontend for submitting queries.
- **Database**: SQLite-based storage for customers, queries, and appointments.

## Technologies Used

- **Backend**: Python Flask
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Agent Logic**: Custom rule-based processing (designed for easy integration with AI models like LangChain/OpenAI)

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/developerom1/AutoServ.git
   cd AutoServ
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```
   pip install flask
   ```

4. Run the application:
   ```
   python app.py
   ```

5. Open your browser and go to `http://127.0.0.1:5000` to access the interface.

## Usage

- Fill in the form with your name, email, phone, and query.
- Submit the query.
- The system will process it, register the query, and respond accordingly (e.g., book an appointment if requested).
- Responses appear in the chat area.

Example Queries:
- "I want to book an appointment for oil change."
- "What is my status?"

## Project Structure

- `app.py`: Main Flask application and routes.
- `agent.py`: Agent logic for processing queries.
- `db.py`: Database functions for CRUD operations.
- `templates/index.html`: Frontend template.
- `autoserv.db`: SQLite database file (created on first run).
- `TODO.md`: Development notes.

## Future Enhancements

- Integrate with real AI models (e.g., OpenAI GPT) for more intelligent responses.
- Add voice support for call center functionality.
- Implement email/SMS notifications.
- Expand automation workflows (e.g., reminders, follow-ups).

## License

This project is for demonstration purposes. Feel free to modify and use as needed.
