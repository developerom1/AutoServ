from db import init_db, register_query, create_customer, book_appointment, get_customer_by_email

# Initialize database
init_db()

def process_query(name: str, email: str, phone: str, query_text: str) -> str:
    """Process a customer query autonomously (demo version without LLM)."""
    # Register query
    customer = get_customer_by_email(email)
    if not customer:
        customer_id = create_customer(name, email, phone)
    else:
        customer_id = customer[0]
    
    register_query(customer_id, query_text)
    
    # Simple rule-based response
    response = f"Thank you, {name}. Your query has been registered. "
    
    query_lower = query_text.lower()
    if "book" in query_lower or "appointment" in query_lower:
        # Extract service and date if possible, else default
        service_type = "General Service"  # Could parse from query
        date_time = "2023-10-01 10:00:00"  # Could parse
        appointment_id = book_appointment(customer_id, service_type, date_time)
        response += f"I've booked an appointment for {service_type} on {date_time}. Appointment ID: {appointment_id}. "
        # Send notification
        print(f"Notification to {email}: Your appointment is booked for {date_time}.")
        response += "A confirmation notification has been sent."
    elif "status" in query_lower or "info" in query_lower:
        if customer:
            response += f"Your info: Name={customer[1]}, Email={customer[2]}, Phone={customer[3]}."
        else:
            response += "Customer info not found."
    else:
        response += "If you need to book a service or check status, let me know!"
    
    return response
