from unittest.mock import patch, MagicMock
import os
from agent_backend.agent import MartAgent, OrderAgent, InvoiceAgent, generate_dummy_invoice

# Patch the environment variable for all tests in this module
@patch.dict(os.environ, {"OPENAI_API_KEY": "dummy_key"})
def test_mart_agent_greet():
    mart_agent = MartAgent()
    with patch('agent_backend.agent.Runner.run_sync') as mock_run_sync:
        mock_run_sync.return_value.final_output = "Hello! Welcome to the mart!"
        response = mart_agent.greet()
        assert response == "Hello! Welcome to the mart!"
        mock_run_sync.assert_called_once_with(mart_agent, "Greet a customer entering the mart.")

@patch.dict(os.environ, {"OPENAI_API_KEY": "dummy_key"})
def test_mart_agent_assist_customer():
    mart_agent = MartAgent()
    with patch('agent_backend.agent.Runner.run_sync') as mock_run_sync:
        mock_run_sync.return_value.final_output = "You can find fresh produce in aisle 3."
        query = "Where can I find fresh produce?"
        response = mart_agent.assist_customer(query)
        assert response == "You can find fresh produce in aisle 3."
        mock_run_sync.assert_called_once_with(mart_agent, f"Customer query: {query}.")

@patch.dict(os.environ, {"OPENAI_API_KEY": "dummy_key"})
def test_order_agent_take_order():
    order_agent = OrderAgent()
    with patch('agent_backend.agent.Runner.run_sync') as mock_run_sync:
        mock_run_sync.return_value.final_output = "Order: 2 apples, 1 loaf of bread."
        customer_request = "I'd like to order 2 apples and 1 loaf of bread."
        response = order_agent.take_order(customer_request)
        assert response == "Order: 2 apples, 1 loaf of bread."
        mock_run_sync.assert_called_once_with(order_agent, f"Customer request: {customer_request}. What is the order?")

@patch.dict(os.environ, {"OPENAI_API_KEY": "dummy_key"})
def test_invoice_agent_create_invoice():
    invoice_agent = InvoiceAgent()
    with patch('agent_backend.agent.Runner.run_sync') as mock_run_sync:
        order_details = "2 apples, 1 loaf of bread"
        expected_invoice_output = (
            f"""
    --- INVOICE ---
    Order Details: {order_details}
    Total Amount: $XX.XX (dummy value)
    Invoice ID: INV-001 (dummy value)
    Date: 2025-10-24 (dummy value)
    ----------------
    """
        )
        mock_run_sync.return_value.final_output = expected_invoice_output

        response = invoice_agent.create_invoice(order_details)

        assert "--- INVOICE ---" in response
        assert "Order Details: 2 apples, 1 loaf of bread" in response
        mock_run_sync.assert_called_once_with(invoice_agent, f"Generate an invoice for the following order: {order_details}")
