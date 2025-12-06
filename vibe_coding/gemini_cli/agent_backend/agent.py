import os
from agents import Agent, Runner, function_tool

# Set your OpenAI API key as an environment variable
# For example: export OPENAI_API_KEY="your_api_key_here"
# Or, if running in a script, you can set it like this (for demonstration purposes only, not recommended for production):
# os.environ["OPENAI_API_KEY"] = "YOUR_OPENAI_API_KEY"

class MartAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Marty",
            instructions="You are a helpful agent for a mart, assisting customers with their queries and purchases. Be polite and concise."
        )

    def greet(self):
        return Runner.run_sync(self, "Greet a customer entering the mart.").final_output

    def assist_customer(self, query: str):
        return Runner.run_sync(self, f"Customer query: {query}.").final_output


class OrderAgent(Agent):
    def __init__(self):
        super().__init__(
            name="OrderTaker",
            instructions="You are an agent responsible for taking customer orders. Collect item names and quantities."
        )

    def take_order(self, customer_request: str):
        return Runner.run_sync(self, f"Customer request: {customer_request}. What is the order?").final_output


@function_tool
def generate_dummy_invoice(order_details: str) -> str:
    """Generates a dummy invoice for the given order details."""
    # In a real scenario, this would interact with an invoicing system
    # For now, we return a simple dummy invoice string
    invoice = f"""
    --- INVOICE ---
    Order Details: {order_details}
    Total Amount: $XX.XX (dummy value)
    Invoice ID: INV-001 (dummy value)
    Date: 2025-10-24 (dummy value)
    ----------------
    """
    return invoice


class InvoiceAgent(Agent):
    def __init__(self):
        super().__init__(
            name="InvoiceGenerator",
            instructions="You are an agent that generates invoices based on order details. Use the generate_dummy_invoice tool.",
            tools=[generate_dummy_invoice]
        )

    def create_invoice(self, order_details: str):
        return Runner.run_sync(self, f"Generate an invoice for the following order: {order_details}").final_output


if __name__ == "__main__":
    # Ensure the OPENAI_API_KEY environment variable is set before running
    if "OPENAI_API_KEY" not in os.environ:
        print("Error: OPENAI_API_KEY environment variable not set.")
        print("Please set it before running the agent. Example: export OPENAI_API_KEY=\"your_api_key_here\"")
    else:
        mart_agent = MartAgent()
        order_agent = OrderAgent()
        invoice_agent = InvoiceAgent()

        print(f"Marty says: {mart_agent.greet()}")
        response = mart_agent.assist_customer("Where can I find fresh produce?")
        print(f"Marty's response to 'Where can I find fresh produce?': {response}")

        print("\n--- Order Agent Interaction ---")
        customer_order_request = "I'd like to order 2 apples and 1 loaf of bread."
        order_details = order_agent.take_order(customer_order_request)
        print(f"Order Agent processed: {order_details}")

        print("\n--- Invoice Agent Interaction ---")
        invoice = invoice_agent.create_invoice(order_details)
        print(f"Invoice Agent generated: {invoice}")
